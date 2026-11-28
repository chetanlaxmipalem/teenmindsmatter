/*
  TEEN MINDS MATTER: ALL THE LINKS, IN ONE PLACE

  Every button on the website, the app, and the QR code pages gets its link
  from this file. Change a link here and it changes everywhere.

  How to add a Google Form link:
    1. In Google Forms, click Send, then the link icon, then Copy.
    2. Paste it between the quote marks below, like this:
         volunteerForm: "https://forms.gle/abc123",
    3. Keep the quote marks and the comma at the end.

  Left empty ("")? The button just says "Link coming soon". Nothing breaks.
*/
window.TMM_LINKS = {
  // Google Forms: paste your links here
  volunteerForm:   "",   // people who want to volunteer
  eventSignupForm: "",   // signing up for an event
  contactForm:     "",   // general questions
  feedbackForm:    "",   // feedback after an event
  partnerForm:     "",   // schools, businesses, or clinics that want to work with TMM

  // Instagram
  instagram: "https://www.instagram.com/teenmindsmatter3/",

  // Where the QR code menu sends people. Leave these as they are.
  appUrl:  "app/",
  siteUrl: "index.html",

  // Optional. Leave empty to hide.
  email:  "",            // a TMM email address, if you want one shown
  donate: ""             // a donation page, if you add one later
};
