# ðŸ›’ Amazon Front End Clone

A frontend clone of Amazon's core e-commerce experience, built with vanilla HTML, CSS, and JavaScript. The project replicates key shopping flows â€” product listing, cart management, checkout, and order tracking â€” with a focus on responsive design and dynamic, JavaScript-driven UI behavior.

---

## ðŸ“‹ Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Pages](#-pages)
- [Testing](#-testing)
- [Roadmap](#-roadmap)
- [License](#-license)
- [Contact](#-contact)

---

## âœ¨ Features

- ðŸ›ï¸ **Product Listing** â€” Browse products in a responsive, Amazon-style grid layout
- ðŸ›’ **Cart Management** â€” Add, update, and remove items from the shopping cart dynamically
- ðŸ’³ **Checkout Flow** â€” Complete a multi-step checkout process
- ðŸ“¦ **Order Tracking** â€” View placed orders and track their status
- ðŸ“± **Responsive Design** â€” Layout adapts across desktop, tablet, and mobile viewports
- âš¡ **Dynamic UI** â€” Cart totals, item counts, and page state update in real time via JavaScript, without full page reloads

---

## ðŸ› ï¸ Tech Stack

- **HTML5** â€” Page structure and semantic markup
- **CSS3** â€” Styling and responsive layout
- **JavaScript (Vanilla)** â€” DOM manipulation, cart logic, and dynamic UI behavior
- **Node.js backend** *(supporting)* â€” Lightweight backend used for data/order handling

---

## ðŸ“ Project Structure

```
AmazonFrontEnd/
â”œâ”€â”€ amazon.html          # Main storefront / product listing page
â”œâ”€â”€ checkout.html         # Checkout flow
â”œâ”€â”€ orders.html            # Order history page
â”œâ”€â”€ tracking.html          # Order tracking page
â”œâ”€â”€ scripts/                # JavaScript logic (cart, rendering, UI behavior)
â”œâ”€â”€ styles/                  # CSS stylesheets
â”œâ”€â”€ images/                   # Product and UI images
â”œâ”€â”€ data/                      # Product/order data (JSON or similar)
â”œâ”€â”€ backend/                    # Supporting backend logic
â””â”€â”€ tests/                       # Test files
```

---

## ðŸš€ Getting Started

This is a static frontend project â€” no build step is required to view the core pages.

### Prerequisites
- A modern web browser
- (Optional) A local static server for correct relative-path/data loading, e.g. the VS Code **Live Server** extension
- Node.js, if running the `backend/` component

### Running Locally

```bash
# Clone the repository
git clone https://github.com/SubhamMandal-2k24/AmazonFrontEnd.git
cd AmazonFrontEnd

# Option 1: Open directly
# Open amazon.html in your browser

# Option 2 (recommended): Serve with a local static server
npx serve .
# or use the VS Code "Live Server" extension and open amazon.html
```

If the `backend/` folder includes its own dependencies:

```bash
cd backend
npm install
npm start
```

---

## ðŸ“„ Pages

| Page | Description |
|---|---|
| `amazon.html` | Main storefront â€” product listing and browsing |
| `checkout.html` | Checkout flow and order confirmation |
| `orders.html` | View past/placed orders |
| `tracking.html` | Track the status of an order |

---

## ðŸ§ª Testing

Test files are included under the `tests/` directory. Refer to that folder for how to run the existing test suite.

---

## ðŸ—ºï¸ Roadmap

- [ ] Add persistent cart storage (localStorage or backend-backed)
- [ ] Expand product data set and add search/filtering
- [ ] Add user authentication for order history
- [ ] Improve accessibility (ARIA labels, keyboard navigation)

---

## ðŸ“„ License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## ðŸ“¬ Contact

**Subham Mandal**
B.Tech CSE (Data Science), Pranveer Singh Institute of Technology, Kanpur

- GitHub: [@SubhamMandal-2k24](https://github.com/SubhamMandal-2k24)
- LinkedIn: [linkedin.com/in/subham-mandal-215383343](https://linkedin.com/in/subham-mandal-215383343)


