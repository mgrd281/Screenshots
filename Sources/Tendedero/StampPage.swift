import AppKit
import ApplicationServices

/// The page a new screenshot or recording shows, for its time stamp: for a
/// part of the screen or a window, the page of the browser window in the
/// picture, and none for another app's; for a whole screen or a whole page,
/// the page of the browser in front.
///
/// Snapfly's own windows, like Settings or Studio, and the Screenshot app's
/// controls, its bar and Markup, come to the front without being what a
/// screenshot shows: Snapfly leaves its own out of what it captures. While
/// one of them is in front, the app in front before it counts.
@MainActor
enum StampPage {
    /// The Screenshot app's controls, in front while its bar or Markup is used.
    static let screenshotControls = "com.apple.screencaptureui"

    /// The app last in front that is neither Snapfly nor the Screenshot
    /// app's controls.
    private static var lastShown: NSRunningApplication?
    private static var watching: NSObjectProtocol?

    /// Starts noting which app comes to the front.
    static func watch() {
        guard watching == nil else { return }
        note(NSWorkspace.shared.frontmostApplication)
        watching = NSWorkspace.shared.notificationCenter.addObserver(
            forName: NSWorkspace.didActivateApplicationNotification, object: nil, queue: .main
        ) { notification in
            let app = notification.userInfo?[NSWorkspace.applicationUserInfoKey] as? NSRunningApplication
            MainActor.assumeIsolated { note(app) }
        }
    }

    private static func note(_ app: NSRunningApplication?) {
        guard let app, isShown(app) else { return }
        lastShown = app
    }

    /// Whether an app in front is what a screenshot can show.
    private static func isShown(_ app: NSRunningApplication) -> Bool {
        app.processIdentifier != ProcessInfo.processInfo.processIdentifier
            && app.bundleIdentifier != screenshotControls
    }

    /// The app a whole screen is taken over: the one in front, or, while
    /// Snapfly or the Screenshot app's controls are, the one before them.
    static var appInFront: NSRunningApplication? {
        if let front = NSWorkspace.shared.frontmostApplication, isShown(front) { return front }
        guard let last = lastShown, !last.isTerminated else { return nil }
        return last
    }

    /// The page a screenshot or recording shows, asked now.
    /// - Parameters:
    ///   - area: where it was taken, in AppKit's screen coordinates; nil
    ///     when that is not known.
    ///   - wholeScreen: a whole screen or a whole page, which shows the app
    ///     in front.
    ///   - ownWindowsShown: taken by the Screenshot app, whose pictures show
    ///     Snapfly's windows too; Snapfly's own captures leave them out, so
    ///     what is behind them is what they show.
    static func page(showing area: CGRect?, wholeScreen: Bool, ownWindowsShown: Bool = false) -> URL? {
        let windows = onScreen()
        // A picture from the Screenshot app of one of Snapfly's own windows
        // floating over the others, like Studio, shows that window: no page.
        if let area, !wholeScreen, ownWindowsShown, showsOwnFloatingWindow(at: CGPoint(x: area.midX, y: area.midY)) {
            return nil
        }
        if let area, !wholeScreen, let windows, let main = NSScreen.screens.first {
            // A part of the screen or a window: the browser window in the
            // picture, its front window or another, found by where it is.
            // Another app's window has none.
            let place = StampSource.fromTop(area, mainHeight: main.frame.maxY)
            let controls = NSRunningApplication.runningApplications(withBundleIdentifier: screenshotControls)
            var skipped = Set(controls.map(\.processIdentifier))
            if !ownWindowsShown { skipped.insert(ProcessInfo.processInfo.processIdentifier) }
            guard let window = StampSource.window(showing: place, in: windows, leaving: skipped),
                  let id = NSRunningApplication(processIdentifier: window.owner)?.bundleIdentifier else { return nil }
            return page(of: id, pid: window.owner, window: window.bounds, front: StampSource.isFront(window, in: windows))
        }
        guard let app = appInFront, let id = app.bundleIdentifier,
              ChatButton.isBrowser(id) || readByAccessibility.contains(id) else { return nil }
        // Only while its front window is there to be seen, on the screen
        // taken: of two screens, each taken whole, one shows the browser.
        if let windows {
            let screen = area.flatMap { area in
                NSScreen.screens.first.map { StampSource.fromTop(area, mainHeight: $0.frame.maxY) }
            }
            guard StampSource.showsFrontWindow(of: app.processIdentifier, in: windows, within: screen) else { return nil }
        }
        let front = windows.flatMap { StampSource.frontWindow(of: app.processIdentifier, in: $0) }
        return page(of: id, pid: app.processIdentifier, window: front?.bounds, front: true)
    }

    /// Browsers that cannot be asked which page they show through Apple
    /// Events, like Firefox, whose page Accessibility tells, where Snapfly
    /// may use it: never in the App Store edition.
    static let readByAccessibility: Set<String> = [
        "org.mozilla.firefox", "org.mozilla.firefoxdeveloperedition", "org.mozilla.nightly",
        "app.zen-browser.zen", "io.gitlab.librewolf-community", "net.waterfox.waterfox",
        "company.thebrowser.dia", "com.kagi.kagimacOS",
    ]

    /// The page a browser shows in its window at `window`, in the window
    /// server's points: its front window's, as it says quickest, another's
    /// by where it is, or, for a browser Apple Events cannot ask, as
    /// Accessibility tells.
    private static func page(of id: String, pid: pid_t, window: CGRect?, front: Bool) -> URL? {
        if ChatButton.isBrowser(id) {
            guard !front, let window else { return ChatButton.page(of: id) }
            return ChatButton.page(of: id, windowAt: window)
        }
        guard readByAccessibility.contains(id) else { return nil }
        return pageByAccessibility(of: pid, window: window)
    }

    /// The page in a browser's window at `bounds`, or its focused window,
    /// as Accessibility tells it: the address of the web page it shows. A
    /// busy browser is given a moment at most.
    private static func pageByAccessibility(of pid: pid_t, window bounds: CGRect?) -> URL? {
        guard !Edition.appStore, AXIsProcessTrusted() else { return nil }
        let app = AXUIElementCreateApplication(pid)
        AXUIElementSetMessagingTimeout(app, 0.3)
        func value(_ element: AXUIElement, _ name: String) -> CFTypeRef? {
            var value: CFTypeRef?
            guard AXUIElementCopyAttributeValue(element, name as CFString, &value) == .success else { return nil }
            return value
        }
        func frame(_ element: AXUIElement) -> CGRect? {
            var point = CGPoint.zero, size = CGSize.zero
            guard let position = value(element, kAXPositionAttribute), let extent = value(element, kAXSizeAttribute),
                  CFGetTypeID(position) == AXValueGetTypeID(), CFGetTypeID(extent) == AXValueGetTypeID(),
                  AXValueGetValue(position as! AXValue, .cgPoint, &point),
                  AXValueGetValue(extent as! AXValue, .cgSize, &size) else { return nil }
            return CGRect(origin: point, size: size)
        }
        var window: AXUIElement?
        if let bounds {
            let windows = value(app, kAXWindowsAttribute) as? [AXUIElement] ?? []
            window = windows.first { element in
                guard let place = frame(element) else { return false }
                return abs(place.minX - bounds.minX) <= 4 && abs(place.minY - bounds.minY) <= 4
            }
        }
        if window == nil, let focused = value(app, kAXFocusedWindowAttribute), CFGetTypeID(focused) == AXUIElementGetTypeID() {
            window = (focused as! AXUIElement)
        }
        guard let window else { return nil }
        // The web page in it, a few hundred elements down at most.
        var queue = [window]
        var looked = 0
        while !queue.isEmpty, looked < 400 {
            let element = queue.removeFirst()
            looked += 1
            if value(element, kAXRoleAttribute) as? String == "AXWebArea" {
                if let url = value(element, "AXURL") as? URL, url.host != nil,
                   ["http", "https"].contains(url.scheme?.lowercased() ?? "") { return url }
                continue
            }
            queue += value(element, kAXChildrenAttribute) as? [AXUIElement] ?? []
        }
        return nil
    }

    /// Whether one of Snapfly's own titled windows that float over the
    /// others, like Studio or an editor, is shown at a point, in AppKit's
    /// screen coordinates. The line and its panels, without a title bar,
    /// do not count.
    private static func showsOwnFloatingWindow(at point: CGPoint) -> Bool {
        NSApp.windows.contains { window in
            window.isVisible && window.isOnActiveSpace && window.level.rawValue > NSWindow.Level.normal.rawValue
                && window.styleMask.contains(.titled) && window.alphaValue > 0 && window.frame.contains(point)
        }
    }

    /// The windows on screen, front to back, as the window server lists
    /// them, which needs no permission. Nil when it could not say.
    private static func onScreen() -> [StampSource.Window]? {
        guard let list = CGWindowListCopyWindowInfo([.optionOnScreenOnly, .excludeDesktopElements], kCGNullWindowID)
                as? [[String: Any]] else { return nil }
        return list.compactMap { info in
            guard let owner = info[kCGWindowOwnerPID as String] as? Int32,
                  let layer = info[kCGWindowLayer as String] as? Int,
                  let number = info[kCGWindowNumber as String] as? Int,
                  let bounds = info[kCGWindowBounds as String] as? NSDictionary,
                  let frame = CGRect(dictionaryRepresentation: bounds as CFDictionary) else { return nil }
            return StampSource.Window(number: number, owner: owner, layer: layer, bounds: frame,
                                      alpha: info[kCGWindowAlpha as String] as? Double ?? 1)
        }
    }
}
