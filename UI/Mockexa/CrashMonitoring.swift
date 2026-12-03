import Foundation
import SentrySwift

enum CrashMonitoring {
    static func start(bundle: Bundle = .main) {
        guard
            let rawDSN = bundle.object(forInfoDictionaryKey: "SENTRY_DSN") as? String
        else { return }

        let dsn = rawDSN.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !dsn.isEmpty, !dsn.contains("$("), !dsn.hasPrefix("YOUR_") else { return }

        let environment = (
            bundle.object(forInfoDictionaryKey: "SENTRY_ENVIRONMENT") as? String
        )?.trimmingCharacters(in: .whitespacesAndNewlines)
        let resolvedEnvironment = environment.flatMap { $0.isEmpty ? nil : $0 } ?? "production"
        let version = bundle.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "0"
        let build = bundle.object(forInfoDictionaryKey: "CFBundleVersion") as? String ?? "0"
        let bundleIdentifier = bundle.bundleIdentifier ?? "com.mockexa.prototype"

        SentrySDK.start { options in
            options.dsn = dsn
            options.environment = resolvedEnvironment
            options.releaseName = "\(bundleIdentifier)@\(version)+\(build)"
            options.dist = build
            options.tracesSampleRate = 0.05
            options.sendDefaultPii = false
            options.attachScreenshot = false
            options.attachViewHierarchy = false
            options.enableMemoryIntrospection = false
            options.enableAutoSessionTracking = true
        }
    }
}
