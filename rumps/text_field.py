from AppKit import NSApplication, NSTextField, NSSecureTextField, NSKeyDown, NSCommandKeyMask


class Editing(NSTextField):
    """NSTextField with cut, copy, paste, undo and selectAll"""
    def performKeyEquivalent_(self, event):
        pass


class SecureEditing(NSSecureTextField):
    """NSSecureTextField with cut, copy, paste, undo and selectAll"""
    def performKeyEquivalent_(self, event):
        pass


def _perform_key_equivalent(self, event):
    pass
