function notify(code, message) {
    var position = "toast-top-center";
    if (window.location.pathname === "authenticate") {
        position = "toast-top-right";
    }
    var position = "toast-top-center";
    toastr.options = {
        "closeButton": true,
        "debug": false,
        "progressBar": true,
        "preventDuplicates": true,
        "positionClass": position,
        "onclick": null,
        "showDuration": "400",
        "hideDuration": "1000",
        "timeOut": "7000",
        "extendedTimeOut": "1000",
        "showEasing": "swing",
        "hideEasing": "linear",
        "showMethod": "slideDown",
        "hideMethod": "slideUp"
    }
    if (code === 200) {
        toastr.success(message);
    } else if (code === 407) {
        toastr.warning(message);
    } else if (code === 500){
        toastr.error(message);
    } else if (code === 201 ){
        toastr.info(message);
    }
}

function notify_info(message) {
    notify(null, message);
}
function notify_success(message) {
    notify(200, message);
}
function notify_warning(message) {
    notify(407, message);
}
function notify_error(message) {
    notify(500, message);
}