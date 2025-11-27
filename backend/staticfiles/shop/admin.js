document.addEventListener("DOMContentLoaded", function() {
  const form = document.getElementById("importExcelForm");
  if (!form) return;

  form.addEventListener("submit", async function(e) {
    e.preventDefault();

    const formData = new FormData(form);
    const response = await fetch("", {
      method: "POST",
      body: formData,
    });

    const result = await response.json();
    const statusDiv = document.getElementById("importStatus");

    if (result.step === "success") {
      statusDiv.innerHTML = `<span style="color:green">${result.message}</span>`;
      setTimeout(() => window.location.reload(), 2000);
    } else {
      statusDiv.innerHTML = `<span style="color:red">Ошибка при импорте</span>`;
    }
  });
});
