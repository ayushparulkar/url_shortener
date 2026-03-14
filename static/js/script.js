function copyShortUrl() {
    const input = document.getElementById("shortUrlInput");
    input.select();
    input.setSelectionRange(0, 99999);

    navigator.clipboard.writeText(input.value)
        .then(() => {
            alert("Short URL copied successfully!");
        })
        .catch(() => {
            alert("Could not copy the URL.");
        });
}