"""TO-DO: Write a description of what this XBlock is."""
import requests
from importlib.resources import files

from web_fragments.fragment import Fragment
from xblock.core import XBlock
from xblock.fields import Integer, String, Scope


class VimeoTranscriptXBlock(XBlock):
    """
    TO-DO: document what your XBlock does.
    """

    # Fields are defined on the class.  You can access them in your code as
    # self.<fieldname>.

    # TO-DO: delete count, and define your own fields.
    count = Integer(
        default=0, scope=Scope.user_state,
        help="A simple counter, to show something happening",
    )

    # --- DEFINE MY FIELDS ---
    # This stores the ID  (e.g., 123456789)
    vimeo_id = String(
        display_name="Vimeo ID",
        scope=Scope.settings,
        default=""
    )

    # This stores the resulting transcript
    transcript_text = String(
        display_name="Transcript",
        scope=Scope.settings,
        default="Transcript will appear here."
    )

    def resource_string(self, path):
        """Handy helper for getting resources from our kit."""
        return files(__package__).joinpath(path).read_text(encoding="utf-8")

    # TO-DO: change this view to display your data your own way.
    def student_view(self, context=None):
        """
        The primary view of the VimeoTranscriptXBlock, shown to students
        when viewing courses.
        """
        """ Old code
        html = self.resource_string("static/html/vimeo_transcript.html")
        frag = Fragment(html.format(self=self))
        frag.add_css(self.resource_string("static/css/vimeo_transcript.css"))
        frag.add_javascript(self.resource_string("static/js/src/vimeo_transcript.js"))
        frag.initialize_js('VimeoTranscriptXBlock')
        return frag """

        """ Before scroll bar html_str = f
         <div class="vimeo-transcript-block" style="border: 1px solid #ddd; padding: 20px; background: #f9f9f9;">
            <h3 style="margin-top: 0;">Vimeo Transcript Fetcher</h3>
            
            <div style="margin-bottom: 15px;">
                <label for="vimeo-id-input">Vimeo Video ID:</label><br>
                <input type="text" id="vimeo-id-input" value="{self.vimeo_id}" placeholder="e.g. 123456789" style="width: 200px; padding: 5px;">
                <button id="fetch-btn" style="padding: 5px 15px; cursor: pointer; background: #007bff; color: white; border: none;">Fetch</button>
            </div>

            <div id="status-message" style="font-style: italic; color: #666; margin-bottom: 10px;"></div>
            
            <div id="transcript-display" style="background: white; border: 1px inset #eee; padding: 10px; min-height: 50px; white-space: pre-wrap;">
                {self.transcript_text}
            </div>
         </div>
         """


        """ before editable html_str = f
        <div class="vimeo-transcript-block" style="border: 1px solid #e0e0e0; border-radius: 8px; padding: 20px; background: #ffffff; box-shadow: 0 2px 4px rgba(0,0,0,0.05); font-family: 'Open Sans', sans-serif;">
            <h3 style="margin-top: 0; color: #0075b4;">Vimeo Transcript Fetcher</h3>
            
            <div style="margin-bottom: 20px; background: #f8f9fa; padding: 15px; border-radius: 5px;">
                <label style="font-weight: bold; display: block; margin-bottom: 5px;">Vimeo Video ID:</label>
                <input type="text" id="vimeo-id-input" value="{self.vimeo_id}" placeholder="e.g. 815667332" style="width: 250px; padding: 8px; border: 1px solid #ccc; border-radius: 4px; margin-right: 10px;">
                <button id="fetch-btn" style="padding: 8px 20px; cursor: pointer; background: #0075b4; color: white; border: none; border-radius: 4px; font-weight: bold;">Fetch Transcript</button>
            </div>

            <div id="status-message" style="font-style: italic; color: #28a745; margin-bottom: 10px; font-weight: bold;"></div>
            
            <div id="transcript-display" style="background: #ffffff; border: 1px solid #eee; border-radius: 4px; padding: 15px; height: 250px; overflow-y: auto; line-height: 1.6; color: #333; font-size: 0.95em;">
                {self.transcript_text}
            </div>
        </div>
        """

        html_str = f"""
        <div class="vimeo-transcript-block" style="border: 1px solid #e0e0e0; border-radius: 8px; padding: 20px; background: #ffffff; box-shadow: 0 2px 4px rgba(0,0,0,0.05); font-family: 'Open Sans', sans-serif;">
            <h3 style="margin-top: 0; color: #0075b4;">Vimeo Transcript Fetcher & Editor</h3>
            
            <div style="margin-bottom: 20px; background: #f8f9fa; padding: 15px; border-radius: 5px;">
                <label style="font-weight: bold; display: block; margin-bottom: 5px;">Vimeo Video ID:</label>
                <input type="text" id="vimeo-id-input" value="{self.vimeo_id}" placeholder="e.g. 815667332" style="width: 250px; padding: 8px; border: 1px solid #ccc; border-radius: 4px; margin-right: 10px;">
                <button id="fetch-btn" style="padding: 8px 20px; cursor: pointer; background: #0075b4; color: white; border: none; border-radius: 4px; font-weight: bold;">Fetch Transcript</button>
            </div>

            <div id="status-message" style="font-style: italic; color: #28a745; margin-bottom: 10px; font-weight: bold;"></div>
            
            <div style="margin-bottom: 10px;">
                <textarea id="transcript-display" style="width: 100%; height: 250px; padding: 15px; border: 1px solid #eee; border-radius: 4px; line-height: 1.6; color: #333; font-size: 0.95em; resize: vertical;">{self.transcript_text}</textarea>
            </div>

            <button id="save-transcript-btn" style="padding: 8px 20px; cursor: pointer; background: #28a745; color: white; border: none; border-radius: 4px; font-weight: bold;">Save Edited Transcript</button>
        </div>
        """
        
        frag = Fragment(html_str)
        frag.add_javascript(self.resource_string("static/js/src/vimeo_transcript.js"))
        frag.initialize_js('VimeoTranscriptXBlock')
        
        return frag

        frag = Fragment(html_str)
        # ADD JS:
        frag.add_javascript(self.resource_string("static/js/src/vimeo_transcript.js"))
        # This tells the browser to initialize the JS 
        frag.initialize_js('VimeoTranscriptXBlock')
        return frag

    # TO-DO: change this handler to perform your own actions.  You may need more
    # than one handler, or you may not need any handlers at all.
    @XBlock.json_handler
    def increment_count(self, data, suffix=''):
        """
        An example handler, which increments the data.
        """
        # Just to show data coming in...
        assert data['hello'] == 'world'

        self.count += 1
        return {"count": self.count}

    # TO-DO: change this to create the scenarios you'd like to see in the
    # workbench while developing your XBlock.
    @staticmethod
    def workbench_scenarios():
        """A canned scenario for display in the workbench."""
        return [
            ("VimeoTranscriptXBlock",
             """<vimeo_transcript/>
             """),
            ("Multiple VimeoTranscriptXBlock",
             """<vertical_demo>
                <vimeo_transcript/>
                <vimeo_transcript/>
                <vimeo_transcript/>
                </vertical_demo>
             """),
        ]

    # --- THE OLD FETCHER LOGIC  ---
    """
    def fetch_vimeo_transcript(self, vimeo_id):
        token = "f7fa2227162aff8cc36bfc91e6726dd3"
        headers = {"Authorization": f"Bearer {token}"}
        api_url = f"https://api.vimeo.com/videos/{vimeo_id}/texttracks"
        
        try:
            response = requests.get(api_url, headers=headers)
            if response.status_code == 200:
                # For Task 3, we'll later add logic here to parse the text
                return "Successfully connected to Vimeo!"
            return f"Vimeo Error: {response.status_code}"
        except Exception as e:
            return f"Error: {str(e)}"

    """
    @XBlock.json_handler
    def handle_fetch_transcript(self, data, suffix=''):
        """
        This handler is called when the user clicks the 'Fetch' button in the browser.
        """
        vimeo_id = data.get('vimeo_id')
    
        if not vimeo_id:
           return {'result': 'error', 'message': 'Please enter a Vimeo ID'}

        # Call the fetch function 
        status_message = self.fetch_vimeo_transcript(vimeo_id)
    
        # Save the ID and status to the XBlock fields so they persist
        self.vimeo_id = vimeo_id
        self.transcript_text = status_message
    
        return {'result': 'success', 'message': status_message}
    

    @XBlock.json_handler
    def handle_save_transcript(self, data, suffix=''):
        """
        Saves the manually edited transcript text back to the XBlock state.
        """
        edited_text = data.get('edited_transcript')
        
        if edited_text is None:
           return {'result': 'error', 'message': 'No text data received.'}
            
        # Update our XBlock storage field permanently
        self.transcript_text = edited_text
        
        return {'result': 'success', 'message': 'Transcript saved successfully!'}

    #-------- The new fetch logic ----------------
    def fetch_vimeo_transcript(self, vimeo_id):
        token = "f7fa2227162aff8cc36bfc91e6726dd3"
        headers = {"Authorization": f"Bearer {token}"}
        # Step 1: Get the list of text tracks
        api_url = f"https://api.vimeo.com/videos/{vimeo_id}/texttracks"
        
        try:
            response = requests.get(api_url, headers=headers)
            if response.status_code == 200:
                data = response.json()
                tracks = data.get('data', [])
                
                if not tracks:
                    return "No transcripts found for this video."

                # Step 2: Find the first English or 'caption' track
                # We look for the download link provided by Vimeo
                download_url = tracks[0].get('link') 
                
                # Step 3: Download the actual VTT file
                vtt_response = requests.get(download_url)
                if vtt_response.status_code == 200:
                    raw_text = vtt_response.text
                    # Step 4: Clean the WebVTT format (removing timestamps)
                    return self.clean_vtt(raw_text)
                
                return "Failed to download transcript file."
            return f"Vimeo API Error: {response.status_code}"
        except Exception as e:
            return f"Logic Error: {str(e)}"


    def clean_vtt(self, vtt_text):
        """
        Simple logic to remove VTT headers and timestamps.
        """
        lines = vtt_text.splitlines()
        clean_lines = []
        for line in lines:
            # Skip VTT header, timestamps, and empty lines
            if "WEBVTT" in line or "-->" in line or not line.strip() or line.strip().isdigit():
                continue
            clean_lines.append(line.strip())
        
        return " ".join(clean_lines)
