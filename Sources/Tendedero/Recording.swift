import AppKit
import AVFoundation
import ScreenCaptureKit
import SwiftUI
import UniformTypeIdentifiers

/// Records the screen from Snapfly itself: an area, a window or a whole
/// screen, chosen on the same still screens as a screenshot. A small capsule
/// above the Dock shows how long it has run, and a click on it stops. The
/// menu bar item and the shortcut stop it too. The recording hangs on the
/// line like one made with the Screenshot app, and Trim trims it.
///
/// Snapfly's own line and controls stay out of the recording. Sound is
/// what Settings › General chooses: none, the Mac's own, the microphone, or
/// both mixed into one track. The microphone is asked for only when chosen.
/// Where the pointer goes, clicks and types meanwhile is noted for Studio,
/// which opens on the recording once it hangs, unless turned off. With the
/// time stamp on, when it began and the page it shows as it changes are
/// noted too, for the band drawn above its picture (`VideoStamp`).
@MainActor
final class Recording {
    static let shared = Recording()

    /// Called with each recording once it is saved.
    var onFinish: (URL) -> Void = { _ in }
    /// Called when a recording starts or ends, for the menu bar item.
    var onChange: () -> Void = {}

    /// From the choice until the file is written.
    private(set) var isRecording = false

    private var recorder: Recorder?
    /// What is done while recording, for Studio.
    private var studio: StudioCapture?
    /// When it began and the pages it shows, with the time stamp on.
    private var stamp: VideoStamp.Sampler?
    /// Recorded without the Mac's pointer, which Snapfly draws (Smooth pointer).
    private var pointerHidden = false
    private var file: URL?
    private var frame = CGRect.zero
    private var started = Date()
    private var tick: Timer?
    private var badge: CaptureBadge?
    private var edge: RecordingEdge?
    /// The recording being saved, from Stop until it hangs.
    private var saving: Task<Void, Never>?

    func start(_ region: Capture.Region) {
        guard !isRecording else { return }
        isRecording = true
        onChange()
        Task { @MainActor in
            do {
                let content = try await SCShareableContent.excludingDesktopWindows(false, onScreenWindowsOnly: true)
                let hidden = SmoothPointer.isOn
                guard let setup = Capture.setup(region, in: content, forVideo: true, showsPointer: !hidden) else {
                    throw RecorderError.nothingToRecord
                }
                try FileManager.default.createDirectory(at: Inbox.folder, withIntermediateDirectories: true)
                // Hidden while it is written, so the folder watcher leaves it alone.
                let file = Inbox.folder.appendingPathComponent(".recording-\(UUID().uuidString).mov")
                let sound = await RecordingSound.usable()
                let recorder = try Recorder(filter: setup.filter, configuration: setup.config, url: file, sound: sound)
                recorder.onFailure = {
                    DispatchQueue.main.async { MainActor.assumeIsolated { Recording.shared.stop() } }
                }
                try await recorder.start()
                self.recorder = recorder
                self.file = file
                self.frame = setup.frame
                let studio = StudioCapture(frame: setup.frame, notesLooks: hidden)
                studio.start()
                self.studio = studio
                self.pointerHidden = hidden
                showControls(for: region, frame: setup.frame)
                // Asked as it starts, while the moment and the page are fresh.
                if TimeStamp.isOn {
                    // A whole screen shows the browser in front; an area or a
                    // window, the browser window in it.
                    let whole: Bool
                    if case .screen = region { whole = true } else { whole = false }
                    let stamp = VideoStamp.Sampler(area: setup.frame, wholeScreen: whole)
                    stamp.start()
                    self.stamp = stamp
                }
            } catch {
                log.error("Could not record the screen: \(error.localizedDescription, privacy: .public)")
                isRecording = false
                onChange()
                Notice.show(L("Could not record the screen."), on: Capture.screen(of: region))
            }
        }
    }

    func stop() {
        guard let recorder, let file else { return }
        self.recorder = nil
        self.file = nil
        let studio = studio
        self.studio = nil
        studio?.stop()
        let stamp = stamp
        self.stamp = nil
        stamp?.stop()
        let pointerHidden = pointerHidden
        self.pointerHidden = false
        hideControls()
        let frame = frame
        let began = started
        saving = Task { @MainActor in
            defer { saving = nil }
            var saved = await recorder.finish()
            // The Mac's sound and the voice, as one track every player and
            // chat plays. Should that fail, both tracks stay, and a note
            // says so.
            if saved, recorder.hasTwoSoundTracks {
                let note = Notice.show(L("Saving the recording…"), working: true)
                let mixed = await SoundMix.mixDown(file)
                Notice.end(note)
                if !mixed {
                    log.error("Could not mix the recording's sound into one track")
                    Notice.show(L("Could not mix the recording’s sound into one track. Some players may play only part of it."),
                                lasting: 6)
                }
                saved = FileManager.default.fileExists(atPath: file.path)
            }
            // When its first picture was taken, by the atomic clock once that
            // has answered, and the pages it showed, for its time stamp.
            var moment: VideoStamp.Record?
            if saved, let stamp, TimeStamp.isOn, let first = recorder.firstPicture {
                moment = await stamp.record(since: first)
            }
            isRecording = false
            onChange()
            guard saved, let url = keep(file, from: frame) else {
                log.error("Could not save a screen recording")
                try? FileManager.default.removeItem(at: file)
                Notice.show(L("Could not save the recording."), on: nil)
                return
            }
            // Kept with the file before it hangs, so the line knows its band.
            let stamped = moment.map { VideoStamp.keep($0, with: url) } ?? false
            // What was done, timed from the first picture, for Studio; made
            // without the Mac's pointer, the recording is kept as it was made
            // for Studio to draw its own on, and the one on the line gets the
            // same pointer once it is drawn in.
            var drawsPointer = false
            if let studio, let first = recorder.firstPicture {
                var events = studio.events(since: first)
                if pointerHidden, !events.pointer.isEmpty { events.drawsPointer = StudioStore.keepClean(url) }
                drawsPointer = events.drawsPointer
                StudioStore.setEvents(events, for: url)
            }
            // Studio works from the recording as it was made, without the
            // band, so what it noted stays where it was.
            if stamped, StudioStore.cleanSource(for: url) == nil { StudioStore.keepClean(url) }
            // For its proof of time, which says when it began.
            TimeProof.began(url, at: began)
            onFinish(url)
            // Snapfly's pointer and the band are drawn in together, in one pass.
            if drawsPointer || stamped { SmoothPointer.addPointer(to: url) }
            // Studio is part of Snapfly Pro; without it, nothing opens and nothing asks.
            if Studio.opensAfterRecording && ProGate.isOpen(.studio) {
                // Once it has flown to the line.
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.7) {
                    MainActor.assumeIsolated { StudioEditor.shared.open(url, justRecorded: true) }
                }
            }
        }
    }

    /// Quitting while the screen is recorded keeps the recording: it stops
    /// and is saved as Stop does, and quitting waits for that, never longer
    /// than `seconds`. Cut off then, it is kept at the next launch.
    func finishBeforeQuitting(within seconds: TimeInterval = 15) async {
        stop()
        // Still starting, there is nothing to save yet.
        guard let saving else { return }
        let note = Notice.show(L("Saving the recording…"), working: true)
        await withCheckedContinuation { (continuation: CheckedContinuation<Void, Never>) in
            let once = ResumeOnce(continuation)
            Task { @MainActor in
                await saving.value
                once.resume()
            }
            DispatchQueue.main.asyncAfter(deadline: .now() + seconds) { once.resume() }
        }
        Notice.end(note)
    }

    /// A recording cut short, by a quit that could not wait or by Snapfly
    /// stopping on its way, is left half written. Written in pieces, it
    /// plays up to its last few seconds: at launch it comes out of hiding
    /// under a name like a recording's and hangs, and a note says so. One
    /// that cannot be read goes to the Trash, where it can be found still,
    /// rather than taking room in hiding for ever; one with nothing in it
    /// goes, as does a sound mix cut short, whose recording is still there.
    static func cleanUp() {
        let folders = [Inbox.legacyFolder, Inbox.folder] + (Workspace.shared.isOn ? [Workspace.shared.landing] : [])
        Task { @MainActor in
            // The Workspace's folder can make the system wait, so this is done
            // off the main thread, as the Workspace's own work is.
            let kept = await Task.detached(priority: .utility) { await Recording.keepCutShort(in: folders) }.value
            guard !kept.isEmpty else { return }
            kept.forEach { Recording.shared.onFinish($0) }
            Notice.show(L("A recording cut short last time was kept. Click to show it in Finder."),
                        done: true, lasting: 8) {
                NSWorkspace.shared.activateFileViewerSelecting(kept)
            }
        }
    }

    /// The recordings cut short in these folders that still play, out of
    /// hiding. Each folder is looked in once.
    nonisolated private static func keepCutShort(in folders: [URL]) async -> [URL] {
        let fm = FileManager.default
        var looked = Set<String>()
        var kept: [URL] = []
        for folder in folders {
            guard looked.insert(folder.standardizedFileURL.path).inserted else { continue }
            for file in (try? fm.contentsOfDirectory(at: folder, includingPropertiesForKeys: nil)) ?? [] {
                let name = file.lastPathComponent
                if name.hasPrefix(".pointer-") || name.hasPrefix(".studio-") {
                    // Snapfly's pointer being drawn into a recording, or a
                    // Studio video being saved, cut short: the recording
                    // itself is still there.
                    try? fm.removeItem(at: file)
                    continue
                }
                if name.hasPrefix(".mix-") {
                    // The recording it was being mixed from is still there.
                    try? fm.removeItem(at: file)
                    continue
                }
                guard name.hasPrefix(".recording-") else { continue }
                switch await leftover(file) {
                case .plays:
                    if let url = bringOut(file) { kept.append(url) }
                case .empty:
                    try? fm.removeItem(at: file)
                case .unreadable:
                    log.error("A recording cut short could not be read, so it went to the Trash")
                    try? fm.trashItem(at: file, resultingItemURL: nil)
                }
            }
        }
        return kept
    }

    /// What a recording cut short holds.
    private enum Leftover {
        /// Pictures to play.
        case plays
        /// Nothing, not even a picture.
        case empty
        /// It could not be opened as a movie.
        case unreadable
    }

    nonisolated private static func leftover(_ file: URL) async -> Leftover {
        let size = (try? file.resourceValues(forKeys: [.fileSizeKey]))?.fileSize ?? 0
        guard size > 0 else { return .empty }
        let asset = AVURLAsset(url: file)
        do {
            let pictures = try await asset.loadTracks(withMediaType: .video)
            let duration = try await asset.load(.duration)
            return !pictures.isEmpty && duration.seconds > 0 ? .plays : .empty
        } catch {
            return .unreadable
        }
    }

    /// Out of hiding, beside where it was, named for when it was made, as a
    /// recording saved is, and readable only by the user.
    nonisolated private static func bringOut(_ file: URL) -> URL? {
        let fm = FileManager.default
        let folder = file.deletingLastPathComponent()
        let stamp = Capture.stamp((try? file.resourceValues(forKeys: [.creationDateKey]))?.creationDate ?? Date())
        var url = folder.appendingPathComponent("Snapfly \(stamp).mov")
        var n = 2
        while fm.fileExists(atPath: url.path) {
            url = folder.appendingPathComponent("Snapfly \(stamp) \(n).mov")
            n += 1
        }
        do {
            try fm.moveItem(at: file, to: url)
        } catch {
            log.error("Could not keep a recording cut short: \(error.localizedDescription, privacy: .private)")
            return nil
        }
        try? fm.setAttributes([.posixPermissions: 0o600], ofItemAtPath: url.path)
        return url
    }

    /// Named like a screenshot, readable only by the user, and tagged with
    /// the area it came from, so it flies from there to the line.
    private func keep(_ file: URL, from rect: CGRect) -> URL? {
        let fm = FileManager.default
        var url = Inbox.folder.appendingPathComponent("Snapfly \(Capture.stamp()).mov")
        var n = 2
        while fm.fileExists(atPath: url.path) {
            url = Inbox.folder.appendingPathComponent("Snapfly \(Capture.stamp()) \(n).mov")
            n += 1
        }
        do {
            try fm.moveItem(at: file, to: url)
        } catch {
            return nil
        }
        try? fm.setAttributes([.posixPermissions: 0o600], ofItemAtPath: url.path)
        let top = NSScreen.screens.first?.frame.maxY ?? rect.maxY
        let area = [rect.minX, top - rect.maxY, rect.width, rect.height].map { Double($0) }
        Capture.tag(url, "com.apple.metadata:kMDItemScreenCaptureGlobalRect", area)
        return url
    }

    // MARK: Controls

    private func showControls(for region: Capture.Region, frame: CGRect) {
        let screen = Capture.screen(of: region) ?? NSScreen.main
        if case .area = region {
            let edge = RecordingEdge(around: frame)
            edge.orderFrontRegardless()
            self.edge = edge
        }
        started = Date()
        let badge = CaptureBadge(kind: .recording, label: L("Stop Recording")) { Recording.shared.stop() }
        badge.show(on: screen)
        self.badge = badge
        tick = Timer.scheduledTimer(withTimeInterval: 1, repeats: true) { _ in
            MainActor.assumeIsolated { Recording.shared.update() }
        }
    }

    private func update() {
        badge?.model.seconds = Int(Date().timeIntervalSince(started))
    }

    private func hideControls() {
        tick?.invalidate()
        tick = nil
        badge?.orderOut(nil)
        badge = nil
        edge?.orderOut(nil)
        edge = nil
    }
}

/// Ends a wait once, whichever comes first: the work done, or the time up.
private final class ResumeOnce: @unchecked Sendable {
    private let lock = NSLock()
    private var continuation: CheckedContinuation<Void, Never>?

    init(_ continuation: CheckedContinuation<Void, Never>) {
        self.continuation = continuation
    }

    func resume() {
        lock.lock()
        let waiting = continuation
        continuation = nil
        lock.unlock()
        waiting?.resume()
    }
}

/// A short note in the same capsule above the Dock: what went wrong, for a
/// few seconds, or what is being made, until it is done. VoiceOver says it
/// too. A click puts it away. It is used instead of a beep wherever a beep
/// would leave the user guessing.
@MainActor
enum Notice {
    /// Nothing shows, as when Snapfly answers an AI app (`MCPMode`).
    static var isSilent = false
    private static var badge: CaptureBadge?
    private static var hide: DispatchWorkItem?
    private static var current: UUID?
    /// The note shown last, whether it still shows or not.
    private static var last: UUID?

    /// Without a screen, on the one with the pointer. Returns which note it
    /// is, so the work that showed it ends only its own.
    /// - Parameters:
    ///   - done: something went as it should, like a file saved, rather
    ///     than wrong.
    ///   - seconds: how long it stays, unless it is working.
    ///   - onClick: what a click does before putting it away, like showing a
    ///     file just saved in Finder.
    @discardableResult
    static func show(_ text: String, on screen: NSScreen? = nil, working: Bool = false, done: Bool = false,
                     lasting seconds: TimeInterval = 4, onClick: (() -> Void)? = nil) -> UUID {
        if isSilent { return UUID() }
        hide?.cancel()
        badge?.orderOut(nil)
        let id = UUID()
        current = id
        last = id
        let kind: CaptureBadgeModel.Kind = working ? .working(text) : (done ? .done(text) : .message(text))
        let badge = CaptureBadge(kind: kind, label: text) {
            onClick?()
            Notice.end(id)
        }
        badge.show(on: screen ?? pointerScreen)
        self.badge = badge
        NSAccessibility.post(element: NSApplication.shared, notification: .announcementRequested,
                             userInfo: [.announcement: text, .priority: NSAccessibilityPriorityLevel.high.rawValue])
        if !working {
            let work = DispatchWorkItem { MainActor.assumeIsolated { Notice.end(id) } }
            hide = work
            DispatchQueue.main.asyncAfter(deadline: .now() + seconds, execute: work)
        }
        return id
    }

    /// A file written over, or moved, and where it is now, from the home
    /// folder down: "Saved to Pictures › Snapfly." A click shows it in Finder.
    static func saved(_ file: URL) {
        let place = Folders.placeName(file.deletingLastPathComponent())
        show(String(format: L("Saved to %@. Click to show it in Finder."), place), done: true, lasting: 6) {
            NSWorkspace.shared.activateFileViewerSelecting([file])
        }
    }

    /// A copy saved as a file of its own, its name and where it is.
    static func savedCopy(_ file: URL) {
        let place = Folders.placeName(file.deletingLastPathComponent())
        show(String(format: L("Saved as %1$@ in %2$@. Click to show it in Finder."), file.lastPathComponent, place),
             done: true, lasting: 6) {
            NSWorkspace.shared.activateFileViewerSelecting([file])
        }
    }

    /// Notes one after the other, each for this long, while no other note
    /// comes after the one before, even one already gone.
    static func show(_ texts: [String], lasting seconds: TimeInterval) {
        guard let first = texts.first else { return }
        let id = show(first, lasting: seconds)
        guard texts.count > 1 else { return }
        DispatchQueue.main.asyncAfter(deadline: .now() + seconds + 0.2) {
            MainActor.assumeIsolated {
                // Put away by its time or by a click, with nothing since.
                guard Notice.last == id else { return }
                Notice.show(Array(texts.dropFirst()), lasting: seconds)
            }
        }
    }

    /// Notes one after the other, as above, once the note that shows now
    /// has gone, so neither hides the other. They give way to a note that
    /// comes meanwhile, like that of a capture started since.
    static func showAfterOthers(_ texts: [String], lasting seconds: TimeInterval) {
        show(texts, after: last, lasting: seconds)
    }

    private static func show(_ texts: [String], after since: UUID?, lasting seconds: TimeInterval) {
        guard !texts.isEmpty, last == since else { return }
        guard current == nil else {
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.3) {
                MainActor.assumeIsolated { Notice.show(texts, after: since, lasting: seconds) }
            }
            return
        }
        show(texts, lasting: seconds)
    }

    /// Puts the note away, unless another one has taken its place.
    static func end(_ id: UUID) {
        guard current == id else { return }
        current = nil
        hide?.cancel()
        hide = nil
        badge?.orderOut(nil)
        badge = nil
    }

    private static var pointerScreen: NSScreen? {
        NSScreen.screens.first { NSMouseInRect(NSEvent.mouseLocation, $0.frame, false) } ?? NSScreen.main
    }
}

/// The countdown before a timed screenshot, in the same capsule above the
/// Dock. A click on it cancels.
@MainActor
final class Countdown {
    static let shared = Countdown()

    private(set) var isRunning = false
    private var deadline = Date()
    private var tick: Timer?
    private var badge: CaptureBadge?
    private var then: () -> Void = {}

    func run(_ seconds: Int, on screen: NSScreen?, then: @escaping () -> Void) {
        end()
        isRunning = true
        deadline = Date().addingTimeInterval(TimeInterval(seconds))
        self.then = then
        let badge = CaptureBadge(kind: .countdown, label: L("Cancel the timer")) { Countdown.shared.end() }
        badge.model.seconds = seconds
        badge.show(on: screen)
        self.badge = badge
        tick = Timer.scheduledTimer(withTimeInterval: 1, repeats: true) { _ in
            MainActor.assumeIsolated { Countdown.shared.update() }
        }
    }

    private func update() {
        let left = Int(deadline.timeIntervalSinceNow.rounded())
        if left > 0 {
            badge?.model.seconds = left
        } else {
            let then = then
            end()
            then()
        }
    }

    func end() {
        tick?.invalidate()
        tick = nil
        badge?.orderOut(nil)
        badge = nil
        then = {}
        isRunning = false
    }
}

enum RecorderError: Error {
    case nothingToRecord
    case cannotWrite
}

/// Writes the frames of a screen stream into a movie, off the main thread.
/// The screen only sends a frame when something changes, so the last one
/// is held until the recording stops.
final class Recorder: NSObject, SCStreamOutput, SCStreamDelegate, @unchecked Sendable {
    /// The system stopped the stream, for example because the window closed.
    var onFailure: () -> Void = {}

    private var capture: SCStream?
    private let writer: AVAssetWriter
    private let input: AVAssetWriterInput
    /// The Mac's own sound and the microphone, each a track of its own while
    /// recording.
    private var macSound: AVAssetWriterInput?
    private var voice: AVAssetWriterInput?
    private var heardMac = false
    private var heardVoice = false
    private let queue = DispatchQueue(label: "de.ghazarian.Snapfly.recorder")
    private var sessionStarted = false
    private var sessionStart = CMTime.invalid
    private var finished = false
    private var lastTime = CMTime.invalid
    private var lastHostTime = CMTime.invalid
    /// When the first picture came, on the host clock, for Studio's events.
    /// Read once `finish` is done.
    private(set) var firstPicture: Double?

    init(filter: SCContentFilter, configuration: SCStreamConfiguration, url: URL,
         sound: RecordingSound = .none) throws {
        writer = try AVAssetWriter(outputURL: url, fileType: .mov)
        // As small as it can be while text stays crisp (`VideoQuality`).
        let frameRate = configuration.minimumFrameInterval.seconds > 0
            ? 1 / configuration.minimumFrameInterval.seconds : 30
        input = AVAssetWriterInput(mediaType: .video, outputSettings: VideoQuality.settings(
            for: writer, width: configuration.width, height: configuration.height,
            frameRate: min(60, frameRate), bitsPerPixel: VideoQuality.recording))
        input.expectsMediaDataInRealTime = true
        super.init()
        // Written in pieces, so a recording cut short, by a quit that could
        // not wait or by a crash, still plays up to its last few seconds.
        writer.movieFragmentInterval = CMTime(seconds: 5, preferredTimescale: 600)
        guard writer.canAdd(input) else { throw RecorderError.cannotWrite }
        writer.add(input)
        if sound.hasMac {
            configuration.capturesAudio = true
            // Snapfly's own sounds, like the shutter, stay out.
            configuration.excludesCurrentProcessAudio = true
            configuration.sampleRate = 48_000
            configuration.channelCount = 2
            let mac = Self.soundInput(channels: 2)
            if writer.canAdd(mac) {
                writer.add(mac)
                macSound = mac
            }
        }
        if sound.hasVoice, #available(macOS 15.0, *) {
            configuration.captureMicrophone = true
            let voice = Self.soundInput(channels: 1)
            if writer.canAdd(voice) {
                writer.add(voice)
                self.voice = voice
            }
        }
        let stream = SCStream(filter: filter, configuration: configuration, delegate: self)
        try stream.addStreamOutput(self, type: .screen, sampleHandlerQueue: queue)
        if macSound != nil { try stream.addStreamOutput(self, type: .audio, sampleHandlerQueue: queue) }
        if voice != nil, #available(macOS 15.0, *) {
            try stream.addStreamOutput(self, type: .microphone, sampleHandlerQueue: queue)
        }
        capture = stream
    }

    /// AAC at 48 kHz, as a movie's sound usually is.
    private static func soundInput(channels: Int) -> AVAssetWriterInput {
        var layout = AudioChannelLayout()
        layout.mChannelLayoutTag = channels == 1 ? kAudioChannelLayoutTag_Mono : kAudioChannelLayoutTag_Stereo
        let input = AVAssetWriterInput(mediaType: .audio, outputSettings: [
            AVFormatIDKey: kAudioFormatMPEG4AAC,
            AVSampleRateKey: 48_000,
            AVNumberOfChannelsKey: channels,
            AVEncoderBitRateKey: channels == 1 ? 96_000 : 160_000,
            AVChannelLayoutKey: Data(bytes: &layout, count: MemoryLayout<AudioChannelLayout>.size),
        ])
        input.expectsMediaDataInRealTime = true
        return input
    }

    /// Both the Mac's sound and the voice were heard, in two tracks to mix
    /// into one once written. Read once `finish` is done.
    var hasTwoSoundTracks: Bool { heardMac && heardVoice }

    func start() async throws {
        guard writer.startWriting() else { throw writer.error ?? RecorderError.cannotWrite }
        do {
            try await capture?.startCapture()
        } catch {
            writer.cancelWriting()
            throw error
        }
    }

    /// Returns whether a movie was written.
    func finish() async -> Bool {
        try? await capture?.stopCapture()
        return await withCheckedContinuation { continuation in
            queue.async {
                self.finished = true
                guard self.sessionStarted, self.lastTime.isValid, self.writer.status == .writing else {
                    self.writer.cancelWriting()
                    continuation.resume(returning: false)
                    return
                }
                // Up to now, even when the screen kept still since the last frame.
                let still = CMTimeSubtract(CMClockGetTime(CMClockGetHostTimeClock()), self.lastHostTime)
                self.writer.endSession(atSourceTime: CMTimeAdd(self.lastTime, CMTimeMaximum(still, .zero)))
                self.input.markAsFinished()
                self.macSound?.markAsFinished()
                self.voice?.markAsFinished()
                self.writer.finishWriting {
                    continuation.resume(returning: self.writer.status == .completed)
                }
            }
        }
    }

    func stream(_ stream: SCStream, didOutputSampleBuffer sampleBuffer: CMSampleBuffer, of type: SCStreamOutputType) {
        guard !finished, sampleBuffer.isValid, writer.status == .writing else { return }
        if type == .audio {
            if append(sampleBuffer, to: macSound) { heardMac = true }
            return
        }
        if #available(macOS 15.0, *), type == .microphone {
            if append(sampleBuffer, to: voice) { heardVoice = true }
            return
        }
        guard type == .screen, Self.isComplete(sampleBuffer) else { return }
        let time = sampleBuffer.presentationTimeStamp
        if !sessionStarted {
            writer.startSession(atSourceTime: time)
            sessionStarted = true
            sessionStart = time
            // The picture's own time, on the clock the events are timed by;
            // when it came, should that clock ever differ.
            let now = StudioCapture.now
            firstPicture = abs(time.seconds - now) < 1 ? time.seconds : now
        }
        guard input.isReadyForMoreMediaData, input.append(sampleBuffer) else { return }
        lastTime = time
        lastHostTime = CMClockGetTime(CMClockGetHostTimeClock())
    }

    /// Sound from the first picture on; what came before it is left out.
    private func append(_ buffer: CMSampleBuffer, to input: AVAssetWriterInput?) -> Bool {
        guard let input, sessionStarted, buffer.presentationTimeStamp >= sessionStart,
              input.isReadyForMoreMediaData else { return false }
        return input.append(buffer)
    }

    func stream(_ stream: SCStream, didStopWithError error: Error) {
        log.error("The screen recording stopped: \(error.localizedDescription, privacy: .public)")
        onFailure()
    }

    /// Frames that carry a new picture, not the ones that say nothing changed.
    private static func isComplete(_ buffer: CMSampleBuffer) -> Bool {
        guard let attachments = CMSampleBufferGetSampleAttachmentsArray(buffer, createIfNecessary: false)
                as? [[SCStreamFrameInfo: Any]],
              let raw = attachments.first?[.status] as? Int,
              let status = SCFrameStatus(rawValue: raw) else { return false }
        return status == .complete
    }
}

// MARK: - The capsule

@MainActor
final class CaptureBadgeModel: ObservableObject {
    enum Kind {
        case countdown, recording
        /// A guide being recorded: how many steps so far.
        case steps
        /// Something that went wrong.
        case message(String)
        /// Something that went as it should, like a file saved.
        case done(String)
        /// Something being made, like a GIF.
        case working(String)
    }

    let kind: Kind
    /// Left on the countdown, or recorded so far.
    @Published var seconds = 0
    /// The steps of a guide so far.
    @Published var steps = 0

    init(kind: Kind) { self.kind = kind }
}

/// A capsule above the Dock, over every app, that never takes the keyboard.
/// It is Snapfly's own window, so it is never in what is taken.
final class CaptureBadge: NSPanel {
    static let margin: CGFloat = 16

    let model: CaptureBadgeModel
    private let content: CaptureBadgeView
    private var screenFrame = CGRect.zero

    init(kind: CaptureBadgeModel.Kind, label: String, action: @escaping () -> Void) {
        let model = CaptureBadgeModel(kind: kind)
        self.model = model
        content = CaptureBadgeView(model: model, label: label, margin: Self.margin, action: action)
        super.init(contentRect: .zero, styleMask: [.borderless, .nonactivatingPanel],
                   backing: .buffered, defer: false)
        isOpaque = false
        backgroundColor = .clear
        hasShadow = false
        level = .statusBar
        collectionBehavior = [.canJoinAllSpaces, .fullScreenAuxiliary, .ignoresCycle, .stationary]
        isReleasedWhenClosed = false
        hidesOnDeactivate = false
        contentView = content
        content.onResize = { [weak self] size in self?.place(size) }
    }

    override var canBecomeKey: Bool { false }
    override var canBecomeMain: Bool { false }

    func show(on screen: NSScreen?) {
        guard let screen = screen ?? NSScreen.main else { return }
        screenFrame = screen.frame
        // Above the Dock, where there is one on this screen.
        screenFrame.origin.y = screen.visibleFrame.minY
        content.layoutSubtreeIfNeeded()
        place(content.fittingSize)
        alphaValue = 0
        orderFrontRegardless()
        NSAnimationContext.runAnimationGroup { context in
            context.duration = 0.15
            self.animator().alphaValue = 1
        }
    }

    /// Centered, so it stays put as the numbers change.
    private func place(_ size: CGSize) {
        guard !screenFrame.isEmpty, frame.size != size else { return }
        setFrame(CGRect(x: (screenFrame.midX - size.width / 2).rounded(),
                        y: screenFrame.minY + 16 - Self.margin,
                        width: size.width, height: size.height), display: true)
    }
}

/// Takes the click itself, as the chat button does: the panel never becomes
/// key, so only a view of its own takes the first click.
private final class CaptureBadgeView: NSView {
    var onResize: (CGSize) -> Void = { _ in }

    private let host: NSHostingView<CaptureBadgeLabel>
    private let margin: CGFloat
    private let action: () -> Void

    init(model: CaptureBadgeModel, label: String, margin: CGFloat, action: @escaping () -> Void) {
        self.margin = margin
        self.action = action
        host = NSHostingView(rootView: CaptureBadgeLabel(model: model))
        host.sizingOptions = [.intrinsicContentSize]
        super.init(frame: .zero)
        host.translatesAutoresizingMaskIntoConstraints = false
        addSubview(host)
        NSLayoutConstraint.activate([
            host.leadingAnchor.constraint(equalTo: leadingAnchor, constant: margin),
            host.trailingAnchor.constraint(equalTo: trailingAnchor, constant: -margin),
            host.topAnchor.constraint(equalTo: topAnchor, constant: margin),
            host.bottomAnchor.constraint(equalTo: bottomAnchor, constant: -margin),
        ])
        setAccessibilityElement(true)
        setAccessibilityRole(.button)
        setAccessibilityLabel(label)
        toolTip = label
    }

    required init?(coder: NSCoder) { fatalError("init(coder:) has not been implemented") }

    override func layout() {
        super.layout()
        let size = CGSize(width: host.intrinsicContentSize.width + 2 * margin,
                          height: host.intrinsicContentSize.height + 2 * margin)
        if size.width > 2 * margin { onResize(size) }
    }

    /// Only the capsule takes the pointer; the shadow's margin lets it through.
    override func hitTest(_ point: NSPoint) -> NSView? {
        let local = convert(point, from: superview)
        return host.frame.contains(local) ? self : nil
    }

    override func acceptsFirstMouse(for event: NSEvent?) -> Bool { true }

    override func accessibilityPerformPress() -> Bool {
        action()
        return true
    }

    override func mouseDown(with event: NSEvent) {}

    override func mouseUp(with event: NSEvent) {
        guard host.frame.contains(convert(event.locationInWindow, from: nil)) else { return }
        action()
    }
}

/// The countdown: a timer, the seconds left and a cross. The recording: a
/// stop button and the time so far. A guide: the stop button and its steps
/// so far.
private struct CaptureBadgeLabel: View {
    @ObservedObject var model: CaptureBadgeModel

    private static let time: DateComponentsFormatter = {
        let f = DateComponentsFormatter()
        f.allowedUnits = [.minute, .second]
        f.unitsStyle = .positional
        f.zeroFormattingBehavior = .pad
        return f
    }()

    var body: some View {
        HStack(spacing: 8) {
            switch model.kind {
            case .countdown:
                Image(systemName: "timer")
                    .font(.system(size: 13, weight: .semibold))
                    .foregroundStyle(.secondary)
                    .padding(.leading, 8)
                Text(model.seconds, format: .number)
                    .font(.system(size: 15, weight: .semibold, design: .rounded))
                    .monospacedDigit()
                    .contentTransition(.numericText(countsDown: true))
                    .animation(.easeOut(duration: 0.15), value: model.seconds)
                Image(systemName: "xmark")
                    .font(.system(size: 9, weight: .bold))
                    .foregroundStyle(.secondary)
                    .frame(width: 22, height: 22)
                    .background(Color.primary.opacity(0.08), in: Circle())
            case .recording:
                Image(systemName: "stop.fill")
                    .font(.system(size: 9, weight: .bold))
                    .foregroundStyle(.white)
                    .frame(width: 22, height: 22)
                    .background(Color.red, in: Circle())
                Text(Self.time.string(from: TimeInterval(model.seconds)) ?? "")
                    .font(.system(size: 13, weight: .semibold, design: .rounded))
                    .monospacedDigit()
                    .padding(.trailing, 8)
            case .steps:
                Image(systemName: "stop.fill")
                    .font(.system(size: 9, weight: .bold))
                    .foregroundStyle(.white)
                    .frame(width: 22, height: 22)
                    .background(Color.red, in: Circle())
                Text(model.steps == 0 ? L("Click through the steps") : String(format: L("Steps: %d"), model.steps))
                    .font(.system(size: 13, weight: .semibold, design: .rounded))
                    .monospacedDigit()
                    .contentTransition(.numericText())
                    .animation(.easeOut(duration: 0.15), value: model.steps)
                    .padding(.trailing, 8)
            case let .message(text):
                Image(systemName: "exclamationmark.triangle.fill")
                    .font(.system(size: 13, weight: .semibold))
                    .foregroundStyle(.secondary)
                    .padding(.leading, 8)
                Text(text)
                    .font(.system(size: 13, weight: .medium))
                    .lineLimit(1)
                    .padding(.trailing, 8)
                    .padding(.vertical, 3)
            case let .done(text):
                Image(systemName: "checkmark.circle.fill")
                    .font(.system(size: 13, weight: .semibold))
                    .foregroundStyle(.secondary)
                    .padding(.leading, 8)
                Text(text)
                    .font(.system(size: 13, weight: .medium))
                    .lineLimit(1)
                    .padding(.trailing, 8)
                    .padding(.vertical, 3)
            case let .working(text):
                ProgressView()
                    .controlSize(.small)
                    .padding(.leading, 6)
                Text(text)
                    .font(.system(size: 13, weight: .medium))
                    .lineLimit(1)
                    .padding(.trailing, 8)
                    .padding(.vertical, 3)
            }
        }
        .padding(4)
        .fixedSize()
        .controlGlass(capsule: true)
        .shadow(color: .black.opacity(hasLiquidGlass ? 0.14 : 0.25), radius: 14, y: 6)
    }
}

/// A thin edge around the area being recorded, just outside it.
private final class RecordingEdge: NSPanel {
    init(around area: CGRect) {
        super.init(contentRect: area.insetBy(dx: -2, dy: -2), styleMask: [.borderless, .nonactivatingPanel],
                   backing: .buffered, defer: false)
        isOpaque = false
        backgroundColor = .clear
        hasShadow = false
        ignoresMouseEvents = true
        level = .statusBar
        collectionBehavior = [.canJoinAllSpaces, .fullScreenAuxiliary, .ignoresCycle, .stationary]
        isReleasedWhenClosed = false
        contentView = RecordingEdgeView()
    }

    override var canBecomeKey: Bool { false }
    override var canBecomeMain: Bool { false }
}

private final class RecordingEdgeView: NSView {
    override func draw(_ dirtyRect: NSRect) {
        // White on dark screens, with a dark line beside it for light ones.
        NSColor.black.withAlphaComponent(0.35).setStroke()
        let outer = NSBezierPath(rect: bounds.insetBy(dx: 0.5, dy: 0.5))
        outer.lineWidth = 1
        outer.stroke()
        NSColor.white.withAlphaComponent(0.9).setStroke()
        let inner = NSBezierPath(rect: bounds.insetBy(dx: 1.5, dy: 1.5))
        inner.lineWidth = 1
        inner.stroke()
    }
}

// MARK: - GIF

/// A recording turned into a looping GIF, which every chat plays inline:
/// at most 10 frames a second and 300 frames, at most 800 points wide.
/// It is saved next to the recording, in Snapfly's folder.
enum GIF {
    static let maxFrames = 300
    static let maxSide = 800

    /// How many frames a second, and how many in all, for a recording this
    /// long: 10 a second, fewer for a long one, so it stays within 300.
    static func plan(for seconds: Double) -> (fps: Double, count: Int) {
        let fps = min(10, Double(maxFrames) / max(seconds, 0.1))
        return (fps, min(maxFrames, max(1, Int(seconds * fps))))
    }

    /// - Parameter name: what the GIF is called; the movie's own name if nil.
    static func make(from movie: URL, named name: String? = nil) async -> URL? {
        let asset = AVURLAsset(url: movie)
        guard let duration = try? await asset.load(.duration), duration.seconds > 0 else { return nil }
        let (fps, count) = plan(for: duration.seconds)
        let generator = AVAssetImageGenerator(asset: asset)
        generator.appliesPreferredTrackTransform = true
        generator.maximumSize = CGSize(width: maxSide, height: maxSide)
        let tolerance = CMTime(seconds: 0.5 / fps, preferredTimescale: 600)
        generator.requestedTimeToleranceBefore = tolerance
        generator.requestedTimeToleranceAfter = tolerance

        let base = name ?? movie.deletingPathExtension().lastPathComponent
        let target = Collage.newFile(base, "gif")
        // Hidden while it is written, so the folder watcher leaves it alone.
        let temp = target.deletingLastPathComponent().appendingPathComponent(".gif-\(UUID().uuidString).gif")
        guard let destination = CGImageDestinationCreateWithURL(temp as CFURL, UTType.gif.identifier as CFString,
                                                                count, nil) else { return nil }
        CGImageDestinationSetProperties(destination, [
            kCGImagePropertyGIFDictionary: [kCGImagePropertyGIFLoopCount: 0],
        ] as CFDictionary)
        let frame = [
            kCGImagePropertyGIFDictionary: [
                kCGImagePropertyGIFDelayTime: 1 / fps,
                kCGImagePropertyGIFUnclampedDelayTime: 1 / fps,
            ],
        ] as CFDictionary
        var added = 0
        for i in 0..<count {
            let time = CMTime(seconds: Double(i) / fps, preferredTimescale: 600)
            guard let image = try? await generator.image(at: time).image else { continue }
            CGImageDestinationAddImage(destination, image, frame)
            added += 1
        }
        let fm = FileManager.default
        guard added == count, CGImageDestinationFinalize(destination) else {
            try? fm.removeItem(at: temp)
            return nil
        }
        do {
            try fm.moveItem(at: temp, to: target)
        } catch {
            try? fm.removeItem(at: temp)
            return nil
        }
        try? fm.setAttributes([.posixPermissions: 0o600], ofItemAtPath: target.path)
        return target
    }
}
