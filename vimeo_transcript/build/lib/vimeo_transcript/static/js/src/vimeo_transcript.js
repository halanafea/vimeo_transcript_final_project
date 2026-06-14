/* Javascript for VimeoTranscriptXBlock. old 
function VimeoTranscriptXBlock(runtime, element) {

    function updateCount(result) {
        $('.count', element).text(result.count);
    }

    var handlerUrl = runtime.handlerUrl(element, 'increment_count');

    $('p', element).click(function(eventObject) {
        $.ajax({
            type: "POST",
            url: handlerUrl,
            data: JSON.stringify({"hello": "world"}),
            success: updateCount
        });
    });

    $(function ($) {
        /* Here's where you'd do things on page load. 
    });
}*/
 

/* JavaScript for VimeoTranscriptXBlock before editable save button)
function VimeoTranscriptXBlock(runtime, element) {

    // 1. Find our UI elements
    var fetchBtn = $('#fetch-btn', element);
    var vimeoIdInput = $('#vimeo-id-input', element);
    var statusMsg = $('#status-message', element);
    var transcriptDisplay = $('#transcript-display', element);

    // 2. This is the "Bridge" URL to your Python handler
    var handlerUrl = runtime.handlerUrl(element, 'handle_fetch_transcript');

    // 3. What happens when the button is clicked
    fetchBtn.click(function(eventObject) {
        var vimeoId = vimeoIdInput.val();
        
        statusMsg.text('Fetching from Vimeo...');
        
        // The AJAX Call
        $.ajax({
            type: "POST",
            url: handlerUrl,
            data: JSON.stringify({"vimeo_id": vimeoId}),
            success: function(data) {
                if (data.result === 'success') {
                    statusMsg.text('Success!');
                    transcriptDisplay.text(data.message);
                } else {
                    statusMsg.text('Error: ' + data.message);
                }
            }
        });
    });

    $(function ($) {
        /* Here's where you'd do initial setup if needed 
    });
}*/


/* JavaScript for VimeoTranscriptXBlock. */
function VimeoTranscriptXBlock(runtime, element) {

    var fetchBtn = $('#fetch-btn', element);
    var saveBtn = $('#save-transcript-btn', element); // Our new button selector
    var vimeoIdInput = $('#vimeo-id-input', element);
    var statusMsg = $('#status-message', element);
    var transcriptDisplay = $('#transcript-display', element);

    // Dynamic URLs pointing to our separate Python handlers
    var fetchHandlerUrl = runtime.handlerUrl(element, 'handle_fetch_transcript');
    var saveHandlerUrl = runtime.handlerUrl(element, 'handle_save_transcript');

    // 1. Fetching Logic (Existing)
    fetchBtn.click(function(eventObject) {
        var vimeoId = vimeoIdInput.val();
        statusMsg.text('Fetching from Vimeo...').css('color', '#0075b4');
        
        $.ajax({
            type: "POST",
            url: fetchHandlerUrl,
            data: JSON.stringify({"vimeo_id": vimeoId}),
            success: function(data) {
                if (data.result === 'success') {
                    statusMsg.text('Success! Ready to edit.').css('color', '#28a745');
                    transcriptDisplay.val(data.message); // Note: textareas use .val() instead of .text()
                } else {
                    statusMsg.text('Error: ' + data.message).css('color', '#dc3545');
                }
            }
        });
    });

    // 2. New Editing/Saving Logic
    saveBtn.click(function(eventObject) {
        var currentText = transcriptDisplay.val(); // Grab whatever the user typed
        statusMsg.text('Saving changes...').css('color', '#ffc107');

        $.ajax({
            type: "POST",
            url: saveHandlerUrl,
            data: JSON.stringify({"edited_transcript": currentText}),
            success: function(data) {
                if (data.result === 'success') {
                    statusMsg.text(data.message).css('color', '#28a745');
                } else {
                    statusMsg.text('Error saving: ' + data.message).css('color', '#dc3545');
                }
            }
        });
    });

    $(function ($) {
        /* Initial setup if needed */
    });
}
