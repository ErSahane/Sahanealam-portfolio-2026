window.addEventListener("load", () => {
  if (!window.tinymce) return;
  tinymce.init({
    selector: "textarea.rich-editor",
    height: 420,
    menubar: false,
    plugins: "lists link code table",
    toolbar: "undo redo | blocks | bold italic | bullist numlist | link table | code",
    branding: false,
    promotion: false,
    content_style: "body{font-family:Inter,Arial,sans-serif;font-size:16px;line-height:1.7}"
  });
});
