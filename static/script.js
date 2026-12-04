document.getElementById("mergeForm").addEventListener("submit", async function(e){

    e.preventDefault();

    let formData = new FormData(this);

    let response = await fetch("/merge", {
        method: "POST",
        body: formData
    });

    let blob = await response.blob();

    let audioURL = URL.createObjectURL(blob);

    document.getElementById("outputAudio").src = audioURL;

});