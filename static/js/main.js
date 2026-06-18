// NayePankh Foundation Management System Client Core Module
document.addEventListener('DOMContentLoaded', function () {
    console.log('NayePankh Foundation Management system initialized successfully.');
    
    // Enable Bootstrap tooltips if any are present
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    if (typeof bootstrap !== 'undefined' && tooltipTriggerList.length > 0) {
        var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }
});
