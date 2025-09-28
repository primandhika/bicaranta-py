document.addEventListener('DOMContentLoaded', function () {
    // Initialize AOS library for animations
    AOS.init({
        duration: 800,
        once: true
    });

    // Select all modals intended for video playback
    const videoModals = document.querySelectorAll('.video-player-modal');

    videoModals.forEach(modal => {
        // Event listener for when the modal is about to be shown
        modal.addEventListener('show.bs.modal', function (event) {
            // Get the button that triggered the modal
            const button = event.relatedTarget;
            // Find the video player element inside this specific modal
            const videoPlayer = modal.querySelector('video');

            // Proceed only if we have a button and a video player
            if (button && videoPlayer) {
                const videoUrl = button.getAttribute('data-video-url');
                if (videoUrl) {
                    // Set the video source and attempt to play it
                    videoPlayer.src = videoUrl;
                    videoPlayer.play().catch(e => {
                        // Autoplay might be blocked by the browser. 
                        // The user can still play it manually using the controls.
                        console.log("Autoplay was prevented: ", e);
                    });
                }
            }
        });

        // Event listener for when the modal has been hidden
        modal.addEventListener('hidden.bs.modal', function () {
            const videoPlayer = modal.querySelector('video');
            if (videoPlayer) {
                // Pause the video and clear the source to stop playback and loading
                videoPlayer.pause();
                videoPlayer.src = ''; 
            }
        });
    });
});
