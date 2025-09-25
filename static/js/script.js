document.addEventListener('DOMContentLoaded', function () {
    // Initialize AOS library
    AOS.init({
        duration: 800,
        once: true
    });

    // Handle the video modal functionality
    const videoModals = document.querySelectorAll('.modal');

    videoModals.forEach(modal => {
        const videoPlayer = modal.querySelector('video');
        
        // When a modal is shown, set the video source and play
        modal.addEventListener('show.bs.modal', function (event) {
            const button = event.relatedTarget; // Button that triggered the modal
            const videoUrl = button.getAttribute('data-video-url');
            videoPlayer.src = videoUrl;
        });

        // When a modal is hidden, pause the video to stop playback
        modal.addEventListener('hidden.bs.modal', function () {
            videoPlayer.pause();
            videoPlayer.src = ""; // Clear the source
        });
    });
});
