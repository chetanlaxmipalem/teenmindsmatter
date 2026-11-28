/*
  TEEN MINDS MATTER — ONE PLACE TO UPDATE LINKS
  ------------------------------------------------
  Every button on the website, the app, and the QR landing page (/go/)
  reads its link from this file. To change a link, edit it here only.

  Leave a value as "" (empty) and the button shows "Link coming soon"
  instead of a broken link.
*/
window.TMM_LINKS = {
  // --- Google Forms (PLACEHOLDERS: paste real links from Google Forms > Send > link icon) ---
  volunteerForm: "",   // e.g. https://forms.gle/xxxxxxxx
  contactForm:   "",
  feedbackForm:  "",
  eventSignupForm: "",
  partnerForm:   "",   // schools / businesses / clinics who want to work with TMM

  // --- Social ---
  instagram: "https://www.instagram.com/teenmindsmatter3/",

  // --- Where the QR landing page (/go/) sends people ---
  // Paths are relative to the site's root folder, so they work on any host.
  // You can also paste a full https:// URL here if the app or site moves.
  appUrl:  "app/",
  siteUrl: "index.html",

  // --- Optional ---
  email: "",           // e.g. hello@yourdomain.org — leave blank to hide
  donate: ""           // donation page, if you add one later
};
