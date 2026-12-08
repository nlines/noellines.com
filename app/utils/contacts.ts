// Contact details, shared by the Contact page and the footer.
export const contacts = [
  { label: 'Email', value: 'contact@noellines.com', href: 'mailto:contact@noellines.com' },
  { label: 'GitHub', value: 'github.com/nlines', href: 'https://github.com/nlines' },
  { label: 'LinkedIn', value: 'linkedin.com/in/noel-lines', href: 'https://www.linkedin.com/in/noel-lines/' },
]

// Web links open in a new tab. A mailto: link hands off to the mail app and must
// not open a blank one.
export const isExternal = (href: string) => href.startsWith('http')
