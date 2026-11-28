import AppKit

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
            // picture, and only while it is the browser's front window, the
            // one whose page the browser says. Another app's window has none.
            let place = StampSource.fromTop(area, mainHeight: main.frame.maxY)
            let controls = NSRunningApplication.runningApplications(withBundleIdentifier: screenshotControls)
            var skipped = Set(controls.map(\.processIdentifier))
            if !ownWindowsShown { skipped.insert(ProcessInfo.processInfo.processIdentifier) }
            guard let window = StampSource.window(showing: place, in: windows, leaving: skipped),
                  let id = NSRunningApplication(processIdentifier: window.owner)?.bundleIdentifier,
                  ChatButton.isBrowser(id), StampSource.isFront(window, in: windows) else { return nil }
            return ChatButton.page(of: id)
        }
        guard let app = appInFront, let id = app.bundleIdentifier, ChatButton.isBrowser(id) else { return nil }
        // Only while its front window is there to be seen, on the screen
        // taken: of two screens, each taken whole, one shows the browser.
        if let windows {
            let screen = area.flatMap { area in
                NSScreen.screens.first.map { StampSource.fromTop(area, mainHeight: $0.frame.maxY) }
            }
            guard StampSource.showsFrontWindow(of: app.processIdentifier, in: windows, within: screen) else { return nil }
        }
        return ChatButton.page(of: id)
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
