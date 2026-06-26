document.addEventListener('DOMContentLoaded', () => {
    const trackingForm = document.getElementById('trackingForm');
    const trackingInput = document.getElementById('trackingId'); // Match your HTML ID
    const resultsSection = document.getElementById('resultsSection');

    if (!trackingForm) {
        console.error("Error: trackingForm not found in HTML!");
        return;
    }

    trackingForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const tId = trackingInput.value.trim();
        console.log("Searching for ID:", tId);
        
        if (!tId) return;

        try {
            // This calls the API path you defined in urls.py
            const response = await fetch(`/api/track/${tId}/`);
            const data = await response.json();

            if (response.ok) {
                console.log("Data found:", data);
                
                // Update the UI with database information
                document.getElementById('displayTrackingId').innerText = data.tracking_id;
                document.getElementById('currentStatus').innerText = data.status;
                document.getElementById('destination').innerText = data.destination;
                document.getElementById('delayPrediction').innerText = data.risk + "%";
                document.getElementById('delayReason').innerText = data.reason;
                
                // Show the hidden results section
                resultsSection.classList.remove('d-none');
                
                // Scroll down to the results automatically
                resultsSection.scrollIntoView({ behavior: 'smooth' });
            } else {
                alert("Tracking ID '" + tId + "' not found in our system.");
            }
        } catch (error) {
            console.error("Connection Error:", error);
            alert("Could not connect to the server. Is the Django server running?");
        }
    });
});