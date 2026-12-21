/*
  Challah Bake 2027 · site settings
  ---------------------------------
  Paste the embed code (or just the URL) you get from each platform between the backticks.
  Leave a value empty and the page shows its "coming soon" state.
*/
window.CB_CONFIG = {
  // TicketSpice ticket page. Used for the fallback "Get tickets" link under the form.
  ticketsLink: "https://JCCAventura.ticketspice.com/9th-annual-challah-bake",

  // How tickets open: "popover" = every "Get tickets" button opens TicketSpice in a large window over the page.
  // Set ticketsPopover to false to show the form inline in the Register section instead (uses ticketsEmbed).
  ticketsPopover: true,

  // Ticket form shown inline in the Register section when ticketsPopover is false. Leave empty to show "Registration opens soon".
  ticketsEmbed: "https://JCCAventura.ticketspice.com/9th-annual-challah-bake",

  // GivingFuel donation page. Opens in a new tab from the "Sponsor" and "Donate now" buttons.
  givingFuelLink: "https://JCCAventura.givingfuel.com/challah-bake",

  // GivingFuel form shown inside the page (URL or embed snippet). Leave empty to show a "Donate now" button card instead.
  givingFuelEmbed: "https://JCCAventura.givingfuel.com/challah-bake",

  // Event start (Miami time). Used by the countdown.
  eventStart: "2027-02-18T18:00:00-05:00",
};
