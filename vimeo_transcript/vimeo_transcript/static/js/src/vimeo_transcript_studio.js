/* JavaScript for VimeoTranscriptXBlock — Studio (teacher edit) view */
function VimeoTranscriptStudio(runtime, element) {

    // --- Element references ---
    var vimeoIdInput = $('#vts-vimeo-id',   element);
    var fetchBtn     = $('#vts-fetch-btn',  element);
    var saveBtn      = $('#vts-save-btn',   element);
    var statusDiv    = $('#vts-status',     element);
    var transcriptTA = $('#vts-transcript', element);

    // --- Handler URLs ---
    var fetchUrl = runtime.handlerUrl(element, 'handle_fetch_transcript');
    var saveUrl  = runtime.handlerUrl(element, 'handle_save_transcript');

    // --- Helpers ---
    function setStatus(msg, type) {
        statusDiv
            .text(msg)
            .removeClass('vts-status--success vts-status--error vts-status--loading')
            .addClass(type ? 'vts-status--' + type : '');
    }

    // --- Fetch button ---
    fetchBtn.on('click', function () {
        var vimeoId = vimeoIdInput.val().trim();
        if (!vimeoId) {
            setStatus('Please enter a Vimeo ID first.', 'error');
            return;
        }

        fetchBtn.prop('disabled', true);
        fetchBtn.find('.vts-btn-text').hide();
        fetchBtn.find('.vts-btn-spinner').show();
        setStatus('Fetching transcript from Vimeo…', 'loading');

        $.ajax({
            type: 'POST',
            url: fetchUrl,
            data: JSON.stringify({ vimeo_id: vimeoId }),
            contentType: 'application/json',
            success: function (data) {
                if (data.result === 'success') {
                    transcriptTA.val(data.transcript);
                    setStatus('Transcript loaded — edit freely, then click Save.', 'success');
                } else {
                    setStatus('Error: ' + data.message, 'error');
                }
            },
            error: function () {
                setStatus('Network error — could not reach the server.', 'error');
            },
            complete: function () {
                fetchBtn.prop('disabled', false);
                fetchBtn.find('.vts-btn-text').show();
                fetchBtn.find('.vts-btn-spinner').hide();
            }
        });
    });

    // --- Save button ---
    saveBtn.on('click', function () {
        var vimeoId    = vimeoIdInput.val().trim();
        var transcript = transcriptTA.val();

        saveBtn.prop('disabled', true);
        setStatus('Saving…', 'loading');

        $.ajax({
            type: 'POST',
            url: saveUrl,
            data: JSON.stringify({ vimeo_id: vimeoId, transcript: transcript }),
            contentType: 'application/json',
            success: function (data) {
                if (data.result === 'success') {
                    setStatus('Saved!', 'success');
                    // Brief pause so teacher sees confirmation, then close modal
                    setTimeout(function () {
                        runtime.notify('save', { state: 'end' });
                    }, 600);
                } else {
                    setStatus('Error: ' + data.message, 'error');
                    saveBtn.prop('disabled', false);
                }
            },
            error: function () {
                setStatus('Network error — changes not saved.', 'error');
                saveBtn.prop('disabled', false);
            }
        });
    });
}
