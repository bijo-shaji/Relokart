// ------------------------------------------------------------
// Back to Top Button
// Show the "Back to Top" button when user scrolls down 100px
// ------------------------------------------------------------
$(document).ready(function () { // Wait until the DOM is fully loaded
    $(window).scroll(function () { // Detect when user scrolls
        if ($(this).scrollTop() > 100) { // If scrolled more than 100px
            $('#back-to-top').fadeIn(); // Show the back-to-top button
        } else { // If scrolled less than 100px
            $('#back-to-top').fadeOut(); // Hide the back-to-top button
        }
    });

    $('#back-to-top').click(function () { // When back-to-top button is clicked
        $("html, body").animate({ scrollTop: 0 }, 600); // Smooth scroll to top in 600ms
        return false; // Prevent default link behavior
    });
});

// ------------------------------------------------------------
// Instagram Feed (Instafeed.js)
// Fetches and displays 6 most recent Instagram images
// ------------------------------------------------------------
$(document).ready(function () { // Wait until DOM is fully loaded
    var userFeed = new Instafeed({ // Create a new Instafeed object
        get: 'user', // Get images from a user
        userId: '4828631159', // Instagram user ID
        accessToken: '4828631159.1677ed0.3e66d0fb39cc4a8383ddd034121c65dc', // Access token
        limit: '6', // Limit to 6 images
        sortBy: 'most-recent', // Sort by most recent posts
        after: function () { // Function to run after images are loaded
            var images = $("#instafeed").find('a'); // Get all anchor elements containing images
            $.each(images, function (index, image) { // Loop through each image
                var delay = (index * 75) + 'ms'; // Create staggered animation delay
                $(image).css('-webkit-animation-delay', delay); // Safari
                $(image).css('-moz-animation-delay', delay); // Firefox
                $(image).css('-ms-animation-delay', delay); // IE
                $(image).css('-o-animation-delay', delay); // Opera
                $(image).css('animation-delay', delay); // Standard CSS
                $(image).addClass('animated flipInX'); // Add animation class
            });
        },
        template: `
            <div class="col-md-4 col-sm-4 col-xs-4"> <!-- Bootstrap column for responsive layout -->
                <div class="insta-image"> <!-- Wrapper for Instagram image -->
                    <a href="{{link}}" target="_blank"> <!-- Link to Instagram post -->
                        <img src="{{image}}" /> <!-- Display image -->
                        <div class="likes">&hearts; {{likes}}</div> <!-- Show number of likes -->
                    </a>
                </div>
            </div>`
    });
    userFeed.run(); // Run the feed to fetch images
});

// ------------------------------------------------------------
// Custom Placeholder for Date Inputs
// Adds placeholder behavior for date inputs
// ------------------------------------------------------------
function addPlaceholder(input) { // Function to add fake placeholder
    if (!input.value) { // If input is empty
        input.classList.add("fake-placeholder"); // Add a custom class
        input.setAttribute("data-placeholder", input.placeholder || ""); // Store original placeholder
        input.setAttribute("type", "text"); // Change type to text for placeholder
        input.value = input.getAttribute("data-placeholder"); // Set visible value
    }
}

function removePlaceholder(input) { // Function to remove fake placeholder
    if (input.classList.contains("fake-placeholder")) { // Only if fake-placeholder exists
        input.value = ""; // Clear input value
        input.setAttribute("type", "date"); // Change type back to date
        input.classList.remove("fake-placeholder"); // Remove custom class
    }
}

// Initialize placeholders on page load
document.addEventListener("DOMContentLoaded", function () { // Run after DOM loads
    const checkin = document.getElementById("checkin"); // Get check-in input
    const checkout = document.getElementById("checkout"); // Get check-out input

    if (checkin) { // If check-in exists
        checkin.placeholder = "Check-in"; // Set placeholder
        addPlaceholder(checkin); // Add fake placeholder
    }
    if (checkout) { // If check-out exists
        checkout.placeholder = "Check-out"; // Set placeholder
        addPlaceholder(checkout); // Add fake placeholder
    }
});

// ------------------------------------------------------------
// Set Minimum Date for Date Inputs
// Prevents selecting a past date
// ------------------------------------------------------------
const today = new Date(); // Get current date
const yyyy = today.getFullYear(); // Get current year
const mm = String(today.getMonth() + 1).padStart(2, '0'); // Get month with leading zero
const dd = String(today.getDate()).padStart(2, '0'); // Get day with leading zero
const todayStr = `${yyyy}-${mm}-${dd}`; // Format as YYYY-MM-DD

document.addEventListener("DOMContentLoaded", function () { // Run after DOM loads
    const ci = document.getElementById('checkin'); // Get check-in input
    const co = document.getElementById('checkout'); // Get check-out input
    if (ci) ci.setAttribute('min', todayStr); // Set minimum date for check-in
    if (co) co.setAttribute('min', todayStr); // Set minimum date for check-out
});

// ------------------------------------------------------------
// Load More Functionality for Accommodation Cards
// Shows 2 cards initially, loads all on button click
// ------------------------------------------------------------
document.addEventListener('DOMContentLoaded', function () { // Run after DOM loads
    const cards = document.querySelectorAll('.accom-card'); // Get all accommodation cards
    const loadBtn = document.getElementById('loadMoreBtn'); // Get Load More button

    // Show only the first 2 cards initially
    cards.forEach((card, index) => {
        if (index < 2) {
            card.style.display = 'block'; // Show first two
        } else {
            card.style.display = 'none'; // Hide the rest
        }
    });

    // Show all cards when Load More button is clicked
    if (loadBtn) {
        loadBtn.addEventListener('click', function () {
            cards.forEach(card => {
                card.style.display = 'block'; // Show all cards
            });
            loadBtn.style.display = 'none'; // Hide Load More button
        });
    }
});

// ------------------------------------------------------------
// +More / -Less Toggle for Extra Content
// ------------------------------------------------------------
function toggleMore(elem) { // Show extra content
    elem.style.display = 'none'; // Hide "+More" button
    elem.nextElementSibling.style.display = 'block'; // Show hidden content
}

function toggleLess(elem) { // Hide extra content
    const extra = elem.parentElement; // Get parent container
    extra.style.display = 'none'; // Hide extra content
    extra.previousElementSibling.style.display = 'inline-block'; // Show "+More" button
}

// ------------------------------------------------------------
// Filter Dropdown Redirect
// ------------------------------------------------------------
const filterLabel = document.querySelector('.filter-label'); // Get filter dropdown
if (filterLabel) {
    filterLabel.addEventListener('change', function () { // On change
        if (this.value) window.location.href = this.value; // Redirect to selected value
    });
}

// ------------------------------------------------------------
// Fetch and Display User Location, Currency & Language
// ------------------------------------------------------------
fetch('https://ipinfo.io/json?token=de6d19a3ce7739') // Fetch user's IP info
    .then(response => response.json()) // Convert response to JSON
    .then(data => {
        const country = data.country || "UN"; // Get country code or UN
        let flag = "🌍"; // Default flag
        let currency = "UN"; // Default currency
        const language = "English"; // Default language

        // Set currency based on country
        if (country === "IN") {
            flag = "🌍";
            currency = "INR";
        } else if (country === "US") {
            flag = "🌍";
            currency = "USD";
        }

        // Display in the HTML element (only if it exists)
        const userLocationEl = document.getElementById('user-location');
        if (userLocationEl) {
            userLocationEl.innerHTML = `${flag} ${currency} | ${language}`;
        }
    })
    .catch(error => { // If error occurs
        const userLocationElErr = document.getElementById('user-location');
        if (userLocationElErr) userLocationElErr.textContent = 'Could not detect location';
        console.error(error); // Log error to console
    });

// ------------------------------------------------------------
// Move Owner Info Below Map on Mobile/Tablet
// ------------------------------------------------------------
if (window.innerWidth <= 992) { // Only apply on mobile/tablet
    const ownerInfo = document.querySelector('.owner__info'); // Get owner info element
    const map = document.querySelector('.location__info-map'); // Get map element

    if (ownerInfo && map) { // If both elements exist
        map.parentNode.insertBefore(ownerInfo, map.nextSibling); // Move owner info below map
    }
}

// ------------------------------------------------------------
// Thumbnail Image Click to Change Main Display
// ------------------------------------------------------------

// Get the main image element that will display the selected thumbnail
const mainDisplay = document.getElementById('mainDisplay');

// Get all thumbnail images
const thumbnails = document.querySelectorAll('.thumbnail');

// Loop through each thumbnail only if both mainDisplay and thumbnails exist
if (mainDisplay && thumbnails && thumbnails.length) {
    thumbnails.forEach(thumbnail => {
        // Add click event listener to each thumbnail
        thumbnail.addEventListener('click', () => {
            // When thumbnail is clicked, set the main display image source
            if (thumbnail.src) mainDisplay.src = thumbnail.src;  // Replace the main image with clicked thumbnail
        });
    });
}

document.addEventListener('DOMContentLoaded', function () {
    // -----------------------
    // Form Validation
    // -----------------------

    // Select the submit button and the form
    const formBtn = document.querySelector('.bk-button'); // The "Get Fare Estimate" button
    const bookingForm = document.getElementById('bookingForm'); // The form element itself

    // Add a click event listener to the submit button
    if (formBtn && bookingForm) {
        formBtn.addEventListener('click', (e) => {

            // Initialize a flag to track if the form is valid
            let isValid = true;

            // Loop through each form group (.bk-group)
            bookingForm.querySelectorAll('.bk-group').forEach(group => {

                // Select the input, select, or textarea inside this group
                const field = group.querySelector('input, select, textarea');

                // Select the span element used to show the error message
                const errorMsg = group.querySelector('.req__txt');

                if (!field || !errorMsg) return; // safety check

                // Flag to check if this particular field is empty
                let isEmpty = false;

                // Special handling for select fields
                if (field.tagName.toLowerCase() === 'select') {
                    // If no value is selected, mark as empty
                    if (!field.value) isEmpty = true;
                } else {
                    // For input or textarea, check if value is empty after trimming whitespace
                    if (!field.value.trim()) isEmpty = true;
                }

                // Show or hide the error message based on whether the field is empty
                if (isEmpty) {
                    errorMsg.style.display = 'block'; // Show the error message
                    isValid = false; // Mark the form as invalid
                } else {
                    errorMsg.style.display = 'none'; // Hide the error message
                }
            });

            // If the form is invalid, prevent the default submit action
            if (!isValid) {
                e.preventDefault(); // Stop form submission
            }
        });
    }

    // -----------------------
    // Set Pickup Date Minimum
    // -----------------------

    // Get today's date in YYYY-MM-DD format
    const today = new Date().toISOString().split('T')[0];

    // Select the pickup date input field
    const pickupDateInput = document.getElementById('pickup_date');

    // Only run if the field exists
    if (pickupDateInput) {
        // Set today's date as the minimum allowed date
        pickupDateInput.min = today;

        // Set today's date as the default value for the input
        pickupDateInput.value = today;
    }
});

// custom.js

// Wait until the entire DOM is loaded before running the script
document.addEventListener('DOMContentLoaded', function () {

    // -------------------------------
    // Center icons (Delivery, Offers, Favorites)
    // -------------------------------

    // Get references to each center icon button by their ID
    const icon1 = document.getElementById('icon1'); // Truck icon
    const icon2 = document.getElementById('icon2'); // Gift icon
    const icon3 = document.getElementById('icon3'); // Star icon

    // Check if icon1 exists on the page, then attach click event
    if (icon1) {
        icon1.addEventListener('click', function () {
            // Show SweetAlert2 popup for Delivery Info
            Swal.fire('Delivery Info', 'Track your deliveries here!', 'info');
        });
    }

    // Check if icon2 exists, attach click event
    if (icon2) {
        icon2.addEventListener('click', function () {
            // Show SweetAlert2 popup for Special Offers
            Swal.fire('Special Offers', 'Check out the latest gifts and deals!', 'success');
        });
    }

    // Check if icon3 exists, attach click event
    if (icon3) {
        icon3.addEventListener('click', function () {
            // Show SweetAlert2 popup for Favorites
            Swal.fire('Favorites', 'Your favorite items saved here!', 'warning');
        });
    }

    // -------------------------------
    // Notification button
    // -------------------------------
    const notifyBtn = document.getElementById('notify-btn'); // Get the notification button
    if (notifyBtn) {
        notifyBtn.addEventListener('click', function () {
            // Show SweetAlert2 popup for notifications
            Swal.fire({
                icon: 'info',
                title: 'Notifications',
                text: 'You have 3 new notifications!',
                confirmButtonColor: '#3085d6',
                confirmButtonText: 'OK'
            });
        });
    }

    // -------------------------------
    // Cart button
    // -------------------------------
    const cartBtn = document.getElementById('cart-btn'); // Get the cart buttonbtn-login-first
    if (cartBtn) {
        cartBtn.addEventListener('click', function () {
            // Alert the user or redirect to cart page (replace with actual redirect later)
            alert("Redirecting to Cart page...");
        });
    }

     // -------------------------------
    // Cart button
    // -------------------------------
    const lgnFrstBtn = document.getElementById('login-first'); // Get the notification button
    if (lgnFrstBtn) {
        lgnFrstBtn.addEventListener('click', function () {
            // Show SweetAlert2 popup for login-first
            Swal.fire({
                icon: 'danger',
                title: 'LOGIN FIRST!!',
                text: 'You have to login first!',
                confirmButtonColor: '#dc4157',
                confirmButtonText: 'OK'
            });
        });
    }

    // -------------------------------
    // Search button (optional)
    // -------------------------------
    const searchBtn = document.getElementById('search-btn'); // Get search button if exists
    if (searchBtn) {
        searchBtn.addEventListener('click', function () {
            // Get the value entered in the search input
            const query = document.getElementById('middle-search').value;

            // Only run if input is not empty
            if (query.trim() !== "") {
                // Alert the search query (replace with actual search redirect later)
                alert("Searching for: " + query);
            }
        });
    }

}); // End of DOMContentLoaded
