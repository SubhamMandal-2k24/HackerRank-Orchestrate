# 🛒 Amazon Front End Clone

A frontend clone of Amazon's core e-commerce experience, built with vanilla HTML, CSS, and JavaScript. The project replicates key shopping flows — product listing, cart management, checkout, and order tracking — with a focus on responsive design and dynamic, JavaScript-driven UI behavior.

---

## 📋 Table of Contents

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

## ✨ Features

- 🛍️ **Product Listing** — Browse products in a responsive, Amazon-style grid layout
- 🛒 **Cart Management** — Add, update, and remove items from the shopping cart dynamically
- 💳 **Checkout Flow** — Complete a multi-step checkout process
- 📦 **Order Tracking** — View placed orders and track their status
- 📱 **Responsive Design** — Layout adapts across desktop, tablet, and mobile viewports
- ⚡ **Dynamic UI** — Cart totals, item counts, and page state update in real time via JavaScript, without full page reloads

---

## 🛠️ Tech Stack

- **HTML5** — Page structure and semantic markup
- **CSS3** — Styling and responsive layout
- **JavaScript (Vanilla)** — DOM manipulation, cart logic, and dynamic UI behavior
- **Node.js backend** *(supporting)* — Lightweight backend used for data/order handling

---

## 📁 Project Structure

```
AmazonFrontEnd/
├── amazon.html          # Main storefront / product listing page
├── checkout.html         # Checkout flow
├── orders.html            # Order history page
├── tracking.html          # Order tracking page
├── scripts/                # JavaScript logic (cart, rendering, UI behavior)
├── styles/                  # CSS stylesheets
├── images/                   # Product and UI images
├── data/                      # Product/order data (JSON or similar)
├── backend/                    # Supporting backend logic
└── tests/                       # Test files
```

---

## 🚀 Getting Started

This is a static frontend project — no build step is required to view the core pages.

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

## 📄 Pages

| Page | Description |
|---|---|
| `amazon.html` | Main storefront — product listing and browsing |
| `checkout.html` | Checkout flow and order confirmation |
| `orders.html` | View past/placed orders |
| `tracking.html` | Track the status of an order |

---

## 🧪 Testing

Test files are included under the `tests/` directory. Refer to that folder for how to run the existing test suite.

---

## 🗺️ Roadmap

- [ ] Add persistent cart storage (localStorage or backend-backed)
- [ ] Expand product data set and add search/filtering
- [ ] Add user authentication for order history
- [ ] Improve accessibility (ARIA labels, keyboard navigation)

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 📬 Contact

**Subham Mandal**
B.Tech CSE (Data Science), Pranveer Singh Institute of Technology, Kanpur

- GitHub: [@SubhamMandal-2k24](https://github.com/SubhamMandal-2k24)
- LinkedIn: [linkedin.com/in/subham-mandal-215383343](https://linkedin.com/in/subham-mandal-215383343)
