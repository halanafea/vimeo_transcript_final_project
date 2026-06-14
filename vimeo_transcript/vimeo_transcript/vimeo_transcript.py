"""XBlock that fetches and displays a Vimeo video transcript."""
import re
import requests
from importlib.resources import files

from web_fragments.fragment import Fragment
from xblock.core import XBlock
from xblock.fields import String, Scope


class VimeoTranscriptXBlock(XBlock):
    """
    Allows course authors to fetch a Vimeo transcript via the Studio edit
    modal, edit it, and save it. Students see a clean read-only view.
    """

    # -------------------------------------------------------------------------
    # Fields — Scope.content: authored once by teacher, same value for all students
    # -------------------------------------------------------------------------

    display_name = String(
        display_name="Vimeo Transcript",
        default="Vimeo Transcript",
        scope=Scope.settings,
        help="The name of this component shown to students and in Studio."
    )

    vimeo_id = String(
        display_name="Vimeo ID",
        scope=Scope.content,
        default=""
    )

    transcript_text = String(
        display_name="Transcript",
        scope=Scope.content,
        default=""
    )

    # -------------------------------------------------------------------------
    # Helpers
    # -------------------------------------------------------------------------

    def resource_string(self, path):
        """Return the text content of a file bundled with this package."""
        return files(__package__).joinpath(path).read_text(encoding="utf-8")

    # -------------------------------------------------------------------------
    # Views
    # -------------------------------------------------------------------------

    def student_view(self, context=None):
        """
        Read-only view shown to students.
        Displays the saved transcript text — no controls whatsoever.
        """
        transcript = self.transcript_text or "No transcript available yet."

        html_str = f"""
        <div class="vimeo-transcript-student">
            <div class="vt-header">
                <svg class="vt-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                    <polyline points="14 2 14 8 20 8"/>
                    <line x1="16" y1="13" x2="8" y2="13"/>
                    <line x1="16" y1="17" x2="8" y2="17"/>
                    <polyline points="10 9 9 9 8 9"/>
                </svg>
                <span class="vt-title">Video Transcript</span>
            </div>
            <div class="vt-body">
                <p class="vt-text">{transcript}</p>
            </div>
        </div>

        <style>
            .vimeo-transcript-student {{
                font-family: Georgia, 'Times New Roman', serif;
                max-width: 780px;
                margin: 0 auto;
                border: 1px solid #d4c5a9;
                border-radius: 4px;
                overflow: hidden;
                background: #fdfaf5;
                box-shadow: 0 2px 8px rgba(0,0,0,0.06);
            }}
            .vt-header {{
                display: flex;
                align-items: center;
                gap: 10px;
                padding: 14px 20px;
                background: #2c3e50;
                color: #e8dfc8;
            }}
            .vt-icon {{
                width: 20px;
                height: 20px;
                flex-shrink: 0;
                color: #c9a84c;
            }}
            .vt-title {{
                font-family: 'Trebuchet MS', sans-serif;
                font-size: 0.95em;
                font-weight: 600;
                letter-spacing: 0.08em;
                text-transform: uppercase;
            }}
            .vt-body {{
                padding: 24px 28px;
            }}
            .vt-text {{
                margin: 0;
                line-height: 1.85;
                color: #3a3228;
                font-size: 0.97em;
                white-space: pre-wrap;
            }}
        </style>
        """

        frag = Fragment(html_str)
        return frag

    def studio_view(self, context=None):
        """
        Edit view shown to teachers when they click the pencil icon in Studio.
        Contains: Vimeo ID input, Fetch button, editable textarea, Save button.
        """
        html_str = f"""
        <div class="vimeo-transcript-studio" id="vimeo-studio-root">

            <!-- Step 1: Fetch -->
            <div class="vts-section">
                <label class="vts-label">Vimeo Video ID</label>
                <div class="vts-row">
                    <input
                        type="text"
                        id="vts-vimeo-id"
                        class="vts-input"
                        value="{self.vimeo_id}"
                        placeholder="e.g. 815667332"
                    >
                    <button id="vts-fetch-btn" class="vts-btn vts-btn--primary">
                        <span class="vts-btn-text">Fetch Transcript</span>
                        <span class="vts-btn-spinner" style="display:none;">⏳</span>
                    </button>
                </div>
                <div id="vts-status" class="vts-status"></div>
            </div>

            <!-- Step 2: Edit -->
            <div class="vts-section">
                <label class="vts-label">
                    Transcript
                    <span class="vts-label-hint">— edit freely before saving</span>
                </label>
                <textarea
                    id="vts-transcript"
                    class="vts-textarea"
                    placeholder="Transcript will appear here after fetching, or paste manually…"
                >{self.transcript_text}</textarea>
            </div>

            <!-- Step 3: Save -->
            <div class="vts-footer">
                <button id="vts-save-btn" class="vts-btn vts-btn--save">
                    Save
                </button>
            </div>

        </div>

        <style>
            .vimeo-transcript-studio {{
                font-family: 'Trebuchet MS', 'Segoe UI', sans-serif;
                padding: 24px;
                background: #f7f8fa;
                min-width: 420px;
            }}
            .vts-section {{
                margin-bottom: 22px;
            }}
            .vts-label {{
                display: block;
                font-size: 0.82em;
                font-weight: 700;
                letter-spacing: 0.07em;
                text-transform: uppercase;
                color: #2c3e50;
                margin-bottom: 8px;
            }}
            .vts-label-hint {{
                font-weight: 400;
                text-transform: none;
                letter-spacing: 0;
                color: #888;
                font-size: 1em;
            }}
            .vts-row {{
                display: flex;
                gap: 10px;
                align-items: center;
            }}
            .vts-input {{
                flex: 1;
                padding: 9px 12px;
                border: 1px solid #c8cdd4;
                border-radius: 4px;
                font-size: 0.95em;
                color: #2c3e50;
                background: #fff;
                outline: none;
                transition: border-color 0.2s;
            }}
            .vts-input:focus {{
                border-color: #2c7be5;
            }}
            .vts-btn {{
                padding: 9px 18px;
                border: none;
                border-radius: 4px;
                font-size: 0.9em;
                font-weight: 600;
                cursor: pointer;
                transition: background 0.2s, opacity 0.2s;
                white-space: nowrap;
            }}
            .vts-btn--primary {{
                background: #2c7be5;
                color: #fff;
            }}
            .vts-btn--primary:hover {{
                background: #1a5fbf;
            }}
            .vts-btn--primary:disabled {{
                opacity: 0.6;
                cursor: not-allowed;
            }}
            .vts-btn--save {{
                background: #27ae60;
                color: #fff;
                padding: 10px 28px;
                font-size: 0.95em;
            }}
            .vts-btn--save:hover {{
                background: #1e8449;
            }}
            .vts-btn--save:disabled {{
                opacity: 0.6;
                cursor: not-allowed;
            }}
            .vts-status {{
                margin-top: 8px;
                font-size: 0.88em;
                min-height: 18px;
                font-style: italic;
            }}
            .vts-status--success {{ color: #27ae60; }}
            .vts-status--error   {{ color: #c0392b; }}
            .vts-status--loading {{ color: #2c7be5; }}
            .vts-textarea {{
                width: 100%;
                height: 260px;
                padding: 12px;
                border: 1px solid #c8cdd4;
                border-radius: 4px;
                font-family: Georgia, serif;
                font-size: 0.93em;
                line-height: 1.75;
                color: #333;
                background: #fff;
                resize: vertical;
                box-sizing: border-box;
                outline: none;
                transition: border-color 0.2s;
            }}
            .vts-textarea:focus {{
                border-color: #2c7be5;
            }}
            .vts-footer {{
                display: flex;
                justify-content: flex-end;
                padding-top: 4px;
            }}
        </style>
        """

        frag = Fragment(html_str)
        frag.add_javascript(self.resource_string("static/js/src/vimeo_transcript_studio.js"))
        frag.initialize_js('VimeoTranscriptStudio')
        return frag

    # -------------------------------------------------------------------------
    # Handlers
    # -------------------------------------------------------------------------

    @XBlock.json_handler
    def handle_fetch_transcript(self, data, suffix=''):
        """Called when the teacher clicks 'Fetch Transcript'."""
        vimeo_id = data.get('vimeo_id', '').strip()

        if not vimeo_id:
            return {'result': 'error', 'message': 'Please enter a Vimeo ID.'}

        transcript = self.fetch_vimeo_transcript(vimeo_id)
        return {'result': 'success', 'transcript': transcript}

    @XBlock.json_handler
    def handle_save_transcript(self, data, suffix=''):
        """
        Called when the teacher clicks Save.
        Persists both the Vimeo ID and the edited transcript to Scope.content.
        """
        vimeo_id    = data.get('vimeo_id', '').strip()
        edited_text = data.get('transcript', '')

        if edited_text is None:
            return {'result': 'error', 'message': 'No transcript data received.'}

        self.vimeo_id        = vimeo_id
        self.transcript_text = edited_text

        return {'result': 'success', 'message': 'Transcript saved successfully!'}

    # -------------------------------------------------------------------------
    # Vimeo API
    # -------------------------------------------------------------------------

    def fetch_vimeo_transcript(self, vimeo_id):
        """Fetch and clean the first available text track for a Vimeo video."""
        token   = ""
        headers = {"Authorization": f"Bearer {token}"}
        api_url = f"https://api.vimeo.com/videos/{vimeo_id}/texttracks"

        try:
            response = requests.get(api_url, headers=headers)

            if response.status_code == 401:
                return "Error: Invalid Vimeo token."
            if response.status_code == 404:
                return "Error: Video not found. Check the Vimeo ID."
            if response.status_code != 200:
                return f"Vimeo API Error: {response.status_code}"

            tracks = response.json().get('data', [])
            if not tracks:
                return "No transcripts found for this video."

            # Prefer English track if available, otherwise take the first one
            chosen = next(
                (t for t in tracks if t.get('language', '').startswith('en')),
                tracks[0]
            )

            download_url = chosen.get('link')
            if not download_url:
                return "Error: No download link found for the transcript."

            vtt_response = requests.get(download_url)
            if vtt_response.status_code != 200:
                return "Failed to download transcript file."

            return self.clean_vtt(vtt_response.text)

        except Exception as e:
            return f"Error: {str(e)}"

    # -------------------------------------------------------------------------
    # VTT Cleaning
    # -------------------------------------------------------------------------

    def clean_vtt(self, vtt_text):
        """
        Parse a WebVTT string and return clean plain text.

        Handles:
        - STYLE, NOTE, REGION blocks (removed entirely)
        - Timestamp lines (00:00:01.000 --> 00:00:04.000)
        - Cue identifiers only when they are the FIRST line of a block
          (avoids dropping single-word caption lines like "okay", "yes")
        - Inline VTT tags (<c>, <i>, <b>, <00:00:01.000>)
        - Duplicate/overlapping caption lines (deduplicated)
        - Trailing content not followed by a blank line (last cue fix)
        """
        # Step 1: Remove STYLE, NOTE, REGION blocks (multi-line)
        vtt_text = re.sub(
            r'(STYLE|NOTE|REGION)[^\n]*\n.*?(?=\n\s*\n|\Z)',
            '',
            vtt_text,
            flags=re.DOTALL
        )

        # Step 2: Guarantee a trailing blank line so the last cue is never lost
        vtt_text = vtt_text.strip() + "\n\n"

        # Step 3: Split into cue blocks separated by blank lines
        blocks = re.split(r'\n\s*\n', vtt_text)

        seen        = set()
        clean_lines = []

        for block in blocks:
            lines = block.strip().splitlines()

            if not lines:
                continue

            # Determine if the first line is a cue identifier so we can skip
            # it safely without risking dropping real caption text elsewhere.
            # A cue identifier is ONLY the very first line of a block AND
            # is either pure digits or a simple slug (no spaces, no punctuation).
            first_line = lines[0].strip()
            start_index = 0
            if re.match(r'^[\w-]+$', first_line):
                start_index = 1  # skip the cue ID line only

            for line in lines[start_index:]:
                line = line.strip()

                if not line:
                    continue

                # Skip the WEBVTT header line
                if re.match(r'^WEBVTT', line):
                    continue

                # Skip timestamp lines e.g. "00:00:01.000 --> 00:00:04.000 ..."
                if re.match(r'^[\d:\.]+\s*-->\s*[\d:\.]+', line):
                    continue

                # Strip inline VTT tags: <c>, <i>, <b>, <00:00:01.500>, etc.
                line = re.sub(r'<[^>]+>', '', line).strip()

                if not line:
                    continue

                # Deduplicate overlapping caption lines
                if line not in seen:
                    seen.add(line)
                    clean_lines.append(line)

        return " ".join(clean_lines)
