// ============================================================================
// HUMAN PATTERNS - HealthKit Integration
// Passive biometric capture on each tap session
// ============================================================================

import HealthKit
import Foundation

/// Data snapshot captured from HealthKit at each log entry
struct BiometricSnapshot: Codable {
    let timestamp: Date

    // Activity (since last log or last hour)
    let stepCount: Int?
    let distanceMeters: Double?
    let activeCalories: Double?
    let flightsClimbed: Int?

    // Heart (point-in-time or recent average)
    let heartRate: Double?           // bpm
    let heartRateVariability: Double? // ms (SDNN)
    let restingHeartRate: Double?

    // Context
    let sleepHoursLastNight: Double?
    let standHours: Int?             // hours stood today
    let exerciseMinutes: Int?        // exercise minutes today

    // Movement patterns
    let walkingSpeed: Double?        // m/s average
    let walkingStepLength: Double?   // meters
    let walkingAsymmetry: Double?    // percentage

    // Encode to compact format
    var compactData: Data {
        try! JSONEncoder().encode(self)
    }
}

/// Extended log entry = tap data + biometrics
struct EnrichedLogEntry: Codable {
    let timestamp: Date

    // Tap-based subjective data (1 byte)
    let energy: Int      // 0-3 (2 bits)
    let mood: Int        // 0-3 (2 bits)
    let stress: Int      // 0-3 (2 bits)
    let focus: Int       // 0-3 (2 bits)

    // Passive biometric snapshot
    let biometrics: BiometricSnapshot

    // Computed: encode subjective to single byte
    var subjectiveByte: UInt8 {
        UInt8((energy & 0x3) << 6 | (mood & 0x3) << 4 | (stress & 0x3) << 2 | (focus & 0x3))
    }
}

// ============================================================================
// HealthKit Manager
// ============================================================================

class HealthKitManager {

    static let shared = HealthKitManager()
    private let healthStore = HKHealthStore()

    // Types we want to read
    private let readTypes: Set<HKObjectType> = [
        // Activity
        HKQuantityType(.stepCount),
        HKQuantityType(.distanceWalkingRunning),
        HKQuantityType(.activeEnergyBurned),
        HKQuantityType(.flightsClimbed),

        // Heart
        HKQuantityType(.heartRate),
        HKQuantityType(.heartRateVariabilitySDNN),
        HKQuantityType(.restingHeartRate),

        // Sleep
        HKCategoryType(.sleepAnalysis),

        // Activity summary
        HKQuantityType(.appleStandTime),
        HKQuantityType(.appleExerciseTime),

        // Walking metrics (iOS 14+)
        HKQuantityType(.walkingSpeed),
        HKQuantityType(.walkingStepLength),
        HKQuantityType(.walkingAsymmetryPercentage),
    ]

    // MARK: - Authorization

    func requestAuthorization() async throws {
        guard HKHealthStore.isHealthDataAvailable() else {
            throw HealthKitError.notAvailable
        }

        try await healthStore.requestAuthorization(toShare: [], read: readTypes)
    }

    // MARK: - Snapshot Capture

    /// Call this when user completes a tap session
    /// Captures biometrics from the last hour (or since last log)
    func captureSnapshot(since lastLogTime: Date? = nil) async -> BiometricSnapshot {
        let now = Date()
        let windowStart = lastLogTime ?? now.addingTimeInterval(-3600) // Default: last hour

        async let steps = fetchSum(.stepCount, from: windowStart, to: now)
        async let distance = fetchSum(.distanceWalkingRunning, from: windowStart, to: now)
        async let calories = fetchSum(.activeEnergyBurned, from: windowStart, to: now)
        async let flights = fetchSum(.flightsClimbed, from: windowStart, to: now)

        async let heartRate = fetchLatest(.heartRate)
        async let hrv = fetchLatest(.heartRateVariabilitySDNN)
        async let restingHR = fetchLatest(.restingHeartRate)

        async let sleepHours = fetchSleepLastNight()
        async let standHours = fetchTodaySum(.appleStandTime)
        async let exerciseMin = fetchTodaySum(.appleExerciseTime)

        async let walkSpeed = fetchLatest(.walkingSpeed)
        async let stepLength = fetchLatest(.walkingStepLength)
        async let asymmetry = fetchLatest(.walkingAsymmetryPercentage)

        return await BiometricSnapshot(
            timestamp: now,
            stepCount: Int(steps ?? 0),
            distanceMeters: distance,
            activeCalories: calories,
            flightsClimbed: Int(flights ?? 0),
            heartRate: heartRate,
            heartRateVariability: hrv,
            restingHeartRate: restingHR,
            sleepHoursLastNight: sleepHours,
            standHours: Int(standHours ?? 0),
            exerciseMinutes: Int(exerciseMin ?? 0),
            walkingSpeed: walkSpeed,
            walkingStepLength: stepLength,
            walkingAsymmetry: asymmetry
        )
    }

    // MARK: - Query Helpers

    private func fetchSum(_ type: HKQuantityTypeIdentifier, from start: Date, to end: Date) async -> Double? {
        let quantityType = HKQuantityType(type)
        let predicate = HKQuery.predicateForSamples(withStart: start, end: end)

        return await withCheckedContinuation { continuation in
            let query = HKStatisticsQuery(
                quantityType: quantityType,
                quantitySamplePredicate: predicate,
                options: .cumulativeSum
            ) { _, statistics, _ in
                let unit = self.unit(for: type)
                let value = statistics?.sumQuantity()?.doubleValue(for: unit)
                continuation.resume(returning: value)
            }
            healthStore.execute(query)
        }
    }

    private func fetchLatest(_ type: HKQuantityTypeIdentifier) async -> Double? {
        let quantityType = HKQuantityType(type)
        let sortDescriptor = NSSortDescriptor(key: HKSampleSortIdentifierStartDate, ascending: false)

        return await withCheckedContinuation { continuation in
            let query = HKSampleQuery(
                sampleType: quantityType,
                predicate: nil,
                limit: 1,
                sortDescriptors: [sortDescriptor]
            ) { _, samples, _ in
                guard let sample = samples?.first as? HKQuantitySample else {
                    continuation.resume(returning: nil)
                    return
                }
                let unit = self.unit(for: type)
                continuation.resume(returning: sample.quantity.doubleValue(for: unit))
            }
            healthStore.execute(query)
        }
    }

    private func fetchTodaySum(_ type: HKQuantityTypeIdentifier) async -> Double? {
        let calendar = Calendar.current
        let startOfDay = calendar.startOfDay(for: Date())
        return await fetchSum(type, from: startOfDay, to: Date())
    }

    private func fetchSleepLastNight() async -> Double? {
        let calendar = Calendar.current
        let now = Date()
        let yesterday = calendar.date(byAdding: .day, value: -1, to: calendar.startOfDay(for: now))!

        let sleepType = HKCategoryType(.sleepAnalysis)
        let predicate = HKQuery.predicateForSamples(withStart: yesterday, end: now)

        return await withCheckedContinuation { continuation in
            let query = HKSampleQuery(
                sampleType: sleepType,
                predicate: predicate,
                limit: HKObjectQueryNoLimit,
                sortDescriptors: nil
            ) { _, samples, _ in
                guard let samples = samples as? [HKCategorySample] else {
                    continuation.resume(returning: nil)
                    return
                }

                // Sum asleep time (excluding inBed)
                let asleepValues: Set<Int> = [
                    HKCategoryValueSleepAnalysis.asleepCore.rawValue,
                    HKCategoryValueSleepAnalysis.asleepDeep.rawValue,
                    HKCategoryValueSleepAnalysis.asleepREM.rawValue,
                    HKCategoryValueSleepAnalysis.asleepUnspecified.rawValue
                ]

                let totalSeconds = samples
                    .filter { asleepValues.contains($0.value) }
                    .reduce(0.0) { $0 + $1.endDate.timeIntervalSince($1.startDate) }

                continuation.resume(returning: totalSeconds / 3600.0)
            }
            healthStore.execute(query)
        }
    }

    private func unit(for type: HKQuantityTypeIdentifier) -> HKUnit {
        switch type {
        case .stepCount, .flightsClimbed: return .count()
        case .distanceWalkingRunning, .walkingStepLength: return .meter()
        case .activeEnergyBurned: return .kilocalorie()
        case .heartRate, .restingHeartRate: return .count().unitDivided(by: .minute())
        case .heartRateVariabilitySDNN: return .secondUnit(with: .milli)
        case .appleStandTime, .appleExerciseTime: return .minute()
        case .walkingSpeed: return .meter().unitDivided(by: .second())
        case .walkingAsymmetryPercentage: return .percent()
        default: return .count()
        }
    }
}

enum HealthKitError: Error {
    case notAvailable
    case authorizationDenied
}

// ============================================================================
// Usage in Tap Session
// ============================================================================

/*

 INTEGRATION FLOW:
 ─────────────────────────────────────────────────────────────────────

 1. User completes tap session (energy=3, mood=2, stress=1, focus=3)

 2. App immediately queries HealthKit:

    let biometrics = await HealthKitManager.shared.captureSnapshot(
        since: lastLogTimestamp  // or nil for "last hour"
    )

 3. Create enriched entry:

    let entry = EnrichedLogEntry(
        timestamp: Date(),
        energy: 3, mood: 2, stress: 1, focus: 3,
        biometrics: biometrics
    )

 4. Store entry (now contains both subjective + objective data)

 ─────────────────────────────────────────────────────────────────────

 RESULTING DATA STRUCTURE (per entry):

 {
   "timestamp": "2024-12-06T14:30:00Z",

   // Subjective (1 byte encoded)
   "energy": 3,
   "mood": 2,
   "stress": 1,
   "focus": 3,

   // Objective (from HealthKit)
   "biometrics": {
     "stepCount": 3420,
     "distanceMeters": 2850.5,
     "activeCalories": 145.2,
     "heartRate": 72.0,
     "heartRateVariability": 45.3,
     "sleepHoursLastNight": 7.2,
     "exerciseMinutes": 25,
     ...
   }
 }

 ─────────────────────────────────────────────────────────────────────

 ANALYSIS OPPORTUNITIES:

 • Correlate HRV with stress (objective vs subjective)
 • Correlate step count with energy levels
 • Sleep → next day mood/energy
 • Exercise minutes → afternoon energy
 • Heart rate trends during high-stress logged periods
 • Walking asymmetry changes with fatigue

 The subjective tap is the "label" - HealthKit provides features.
 This is a labeled dataset for personal ML.

 ─────────────────────────────────────────────────────────────────────

 */
