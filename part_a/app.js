// ---------- Small helpers ----------

// Makes an HTML element with optional class and text
function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
}

// Reads a JSON file from the server
async function loadJson(path) {
    const response = await fetch(path);
    if (!response.ok) throw new Error("Could not load " + path);
    return response.json();
}

// 4.6 -> "★★★★★" style stars (rounded)
function stars(rating) {
    const full = Math.round(rating);
    return "★".repeat(full) + "☆".repeat(5 - full);
}

function formatPrice(amount) {
    return "₹" + amount.toLocaleString("en-IN");
}

// A white card with a title, used for each section of the page
function makeSection(title, contentNode) {
    const section = el("section");
    section.appendChild(el("h2", "", title));
    section.appendChild(contentNode);
    return section;
}

// ---------- Offer banner ----------
// Shows the banner only if today is between startDate and endDate.
function showOfferIfActive(offer) {
    const banner = document.getElementById("offer-banner");
    const now = new Date();
    const isActive =
        offer.enabled &&
        now >= new Date(offer.startDate) &&
        now <= new Date(offer.endDate);

    if (isActive) {
        banner.textContent = offer.message;
        banner.hidden = false;
    } else {
        banner.hidden = true;
    }
}

// ---------- Product page ----------
function renderProduct(product) {
    document.title = product.name + " | Daily Brew";
    document.documentElement.style.setProperty("--accent", product.accentColor);

    const main = document.getElementById("product");
    main.innerHTML = ""; // clear anything old

    // Top part: picture, name, price
    main.appendChild(el("div", "hero", product.emoji));
    main.appendChild(el("h1", "", product.name));
    main.appendChild(el("p", "pack", product.pack));
    main.appendChild(el("p", "tagline", product.tagline));

    const discountPercent = Math.round(((product.mrp - product.price) / product.mrp) * 100);
    const priceRow = el("div", "price-row");
    priceRow.appendChild(el("span", "price", formatPrice(product.price)));
    priceRow.appendChild(el("span", "mrp", formatPrice(product.mrp)));
    priceRow.appendChild(el("span", "discount", discountPercent + "% off"));
    main.appendChild(priceRow);

    main.appendChild(el("button", "buy-button", "Add to cart"));

    // Benefits
    const benefitsList = el("ul");
    product.benefits.forEach((b) => benefitsList.appendChild(el("li", "", b)));
    main.appendChild(makeSection("Benefits", benefitsList));

    // Ingredients
    main.appendChild(makeSection("Ingredients", el("p", "", product.ingredients)));

    // How to serve
    const stepsList = el("ol");
    product.howToServe.forEach((s) => stepsList.appendChild(el("li", "", s)));
    main.appendChild(makeSection("How to serve", stepsList));

    // FAQs (click a question to open the answer)
    const faqBox = el("div");
    product.faqs.forEach((faq) => {
        const item = el("details");
        item.appendChild(el("summary", "", faq.q));
        item.appendChild(el("p", "", faq.a));
        faqBox.appendChild(item);
    });
    main.appendChild(makeSection("FAQs", faqBox));

    // Reviews
    const reviewBox = el("div");
    const summary = el("p", "rating-summary");
    summary.appendChild(el("span", "stars", stars(product.reviews.rating)));
    summary.appendChild(
        document.createTextNode(
            " " + product.reviews.rating + " (" + product.reviews.count + " reviews)"
        )
    );
    reviewBox.appendChild(summary);

    product.reviews.items.forEach((r) => {
        const review = el("div", "review");
        const top = el("div");
        top.appendChild(el("span", "review-name", r.name + "  "));
        top.appendChild(el("span", "stars", stars(r.rating)));
        review.appendChild(top);
        review.appendChild(el("p", "", r.text));
        reviewBox.appendChild(review);
    });
    main.appendChild(makeSection("Reviews", reviewBox));
}

// ---------- Start the page ----------
async function start() {
    // Which product? Read it from the address, e.g. index.html?product=hazelnut-cold-brew
    const DEFAULT_PRODUCT = "classic-cold-brew";
    let productId = new URLSearchParams(window.location.search).get("product") || DEFAULT_PRODUCT;

    // Only allow safe file names (letters, numbers, dashes)
    if (!/^[a-z0-9-]+$/.test(productId)) productId = DEFAULT_PRODUCT;

    // Highlight the active link in the switcher
    const activeLink = document.getElementById(
        productId === "hazelnut-cold-brew" ? "link-hazelnut" : "link-classic"
    );
    activeLink.classList.add("active");

    try {
        const offer = await loadJson("data/offer.json");
        showOfferIfActive(offer);

        const product = await loadJson("data/" + productId + ".json");
        renderProduct(product);
    } catch (error) {
        const main = document.getElementById("product");
        main.appendChild(
            el("p", "error", "Sorry, something went wrong loading this page. " + error.message)
        );
    }
}

start();