"""Voice dependencies are intentionally optional; no audio is captured by default."""
from voice.command_parser import parse_command
class VoiceHandler:
    def parse(self, recognized_text): return parse_command(recognized_text)
