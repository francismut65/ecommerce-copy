// API Configuration
const API_URL = window.location.protocol === 'file:'
    ? 'http://localhost:5000/api'
    : `${window.location.origin}/api`;

// State Management
let state = {
    user: null,
    token: localStorage.getItem('token'),
    products: [],
    cart: [],
    currentProduct: null,
    filters: {
        category: 'all',
        search: ''
    }
};

// ==================== INITIALIZATION ====================

document.addEventListener('DOMContentLoaded', () => {
    initializeApp();
});

async function initializeApp() {
    // Load user if token exists
    if (state.token) {
        await loadUser();
    }
    
    // Load products
    await loadProducts();
    
    // Setup event listeners
    setupEventListeners();
    
    // Load cart if user is logged in
    if (state.user) {
        await loadCart();
    }
}

function setupEventListeners() {
    // Search
    const searchInput = document.getElementById('searchInput');
    searchInput.addEventListener('input', debounce(handleSearch, 300));
    
    // Filter buttons
    const filterBtns = document.querySelectorAll('.filter-btn');
    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => handleFilter(btn));
    });
    
    // Auth button
    document.getElementById('authBtn').addEventListener('click', openAuthModal);
    
    // Cart button
    document.getElementById('cartBtn').addEventListener('click', openCart);
    
    // Auth forms
    document.getElementById('loginForm').addEventListener('submit', handleLogin);
    document.getElementById('registerForm').addEventListener('submit', handleRegister);
    
    // Checkout
    document.getElementById('checkoutBtn').addEventListener('click', openCheckoutModal);
    document.getElementById('checkoutForm').addEventListener('submit', handleCheckout);
    
    // Card number formatting
    document.getElementById('cardNumber').addEventListener('input', formatCardNumber);
    document.getElementById('cardExpiry').addEventListener('input', formatExpiry);
}

// ==================== AUTHENTICATION ====================

async function handleLogin(e) {
    e.preventDefault();
    showLoading();
    
    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;
    
    try {
        const response = await fetch(`${API_URL}/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            state.token = data.token;
            state.user = data.user;
            localStorage.setItem('token', data.token);
            
            closeAuthModal();
            updateAuthUI();
            showToast('Welcome back!');
            await loadCart();
        } else {
            showToast(data.message || 'Login failed', 'error');
        }
    } catch (error) {
        showToast('Network error. Please try again.', 'error');
    } finally {
        hideLoading();
    }
}

async function handleRegister(e) {
    e.preventDefault();
    showLoading();
    
    const name = document.getElementById('registerName').value;
    const email = document.getElementById('registerEmail').value;
    const password = document.getElementById('registerPassword').value;
    
    try {
        const response = await fetch(`${API_URL}/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name, email, password })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            state.token = data.token;
            state.user = data.user;
            localStorage.setItem('token', data.token);
            
            closeAuthModal();
            updateAuthUI();
            showToast('Account created successfully!');
            await loadCart();
        } else {
            showToast(data.message || 'Registration failed', 'error');
        }
    } catch (error) {
        showToast('Network error. Please try again.', 'error');
    } finally {
        hideLoading();
    }
}

function logout() {
    state.user = null;
    state.token = null;
    state.cart = [];
    localStorage.removeItem('token');
    updateAuthUI();
    updateCartBadge();
    showToast('Logged out successfully');
}

function updateAuthUI() {
    const authBtn = document.getElementById('authBtn');
    if (state.user) {
        authBtn.textContent = state.user.name;
        authBtn.onclick = () => {
            if (confirm('Do you want to logout?')) {
                logout();
            }
        };
    } else {
        authBtn.textContent = 'Sign In';
        authBtn.onclick = openAuthModal;
    }
}

async function loadUser() {
    try {
        const response = await fetch(`${API_URL}/cart`, {
            headers: { 'Authorization': `Bearer ${state.token}` }
        });
        
        if (response.ok) {
            updateAuthUI();
        } else {
            logout();
        }
    } catch (error) {
        console.error('Failed to load user:', error);
    }
}

// ==================== PRODUCTS ====================

async function loadProducts() {
    showLoading();
    
    try {
        let url = `${API_URL}/products`;
        const params = new URLSearchParams();
        
        if (state.filters.category !== 'all') {
            params.append('category', state.filters.category);
        }
        
        if (state.filters.search) {
            params.append('search', state.filters.search);
        }
        
        if (params.toString()) {
            url += `?${params.toString()}`;
        }
        
        const response = await fetch(url);
        state.products = await response.json();
        
        renderProducts();
    } catch (error) {
        showToast('Failed to load products', 'error');
    } finally {
        hideLoading();
    }
}

function renderProducts() {
    const grid = document.getElementById('productsGrid');
    
    if (state.products.length === 0) {
        grid.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">🔍</div>
                <h3>No products found</h3>
                <p>Try adjusting your filters or search terms</p>
            </div>
        `;
        return;
    }
    
    grid.innerHTML = state.products.map(product => `
        <div class="product-card" onclick="openProductDetail(${product.id})">
            <img src="${product.image}" alt="${product.name}" class="product-image">
            <div class="product-info">
                <p class="product-category">${product.category}</p>
                <h3 class="product-name">${product.name}</h3>
                <p class="product-price">$${product.price.toFixed(2)}</p>
            </div>
            <button class="quick-add" onclick="event.stopPropagation(); quickAddToCart(${product.id})">
                Quick Add
            </button>
        </div>
    `).join('');
}

function handleSearch(e) {
    state.filters.search = e.target.value;
    loadProducts();
}

function handleFilter(btn) {
    // Update active state
    document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    
    // Update filter
    state.filters.category = btn.dataset.category;
    loadProducts();
}

async function openProductDetail(productId) {
    showLoading();
    
    try {
        const response = await fetch(`${API_URL}/products/${productId}`);
        state.currentProduct = await response.json();
        
        document.getElementById('productDetailImage').src = state.currentProduct.image;
        document.getElementById('productDetailName').textContent = state.currentProduct.name;
        document.getElementById('productDetailCategory').textContent = state.currentProduct.category;
        document.getElementById('productDetailPrice').textContent = `$${state.currentProduct.price.toFixed(2)}`;
        document.getElementById('productDetailDescription').textContent = state.currentProduct.description;
        document.getElementById('quantityInput').value = 1;
        
        document.getElementById('addToCartBtn').onclick = () => addToCartFromDetail();
        
        document.getElementById('productModal').classList.add('active');
    } catch (error) {
        showToast('Failed to load product details', 'error');
    } finally {
        hideLoading();
    }
}

function closeProductModal() {
    document.getElementById('productModal').classList.remove('active');
}

function incrementQuantity() {
    const input = document.getElementById('quantityInput');
    input.value = parseInt(input.value) + 1;
}

function decrementQuantity() {
    const input = document.getElementById('quantityInput');
    if (parseInt(input.value) > 1) {
        input.value = parseInt(input.value) - 1;
    }
}

// ==================== CART ====================

async function quickAddToCart(productId) {
    if (!state.user) {
        openAuthModal();
        showToast('Please sign in to add items to cart', 'error');
        return;
    }
    
    await addToCart(productId, 1);
}

async function addToCartFromDetail() {
    if (!state.user) {
        openAuthModal();
        showToast('Please sign in to add items to cart', 'error');
        return;
    }
    
    const quantity = parseInt(document.getElementById('quantityInput').value);
    await addToCart(state.currentProduct.id, quantity);
    closeProductModal();
}

async function addToCart(productId, quantity = 1) {
    showLoading();
    
    try {
        const response = await fetch(`${API_URL}/cart`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${state.token}`
            },
            body: JSON.stringify({ product_id: productId, quantity })
        });
        
        if (response.ok) {
            await loadCart();
            showToast('Added to cart!');
        } else {
            const data = await response.json();
            showToast(data.message || 'Failed to add to cart', 'error');
        }
    } catch (error) {
        showToast('Network error. Please try again.', 'error');
    } finally {
        hideLoading();
    }
}

async function loadCart() {
    if (!state.user) return;
    
    try {
        const response = await fetch(`${API_URL}/cart`, {
            headers: { 'Authorization': `Bearer ${state.token}` }
        });
        
        if (response.ok) {
            const data = await response.json();
            state.cart = data;
            updateCartBadge();
        }
    } catch (error) {
        console.error('Failed to load cart:', error);
    }
}

function updateCartBadge() {
    const badge = document.getElementById('cartBadge');
    const count = state.cart.items ? state.cart.items.length : 0;
    badge.textContent = count;
}

async function openCart() {
    if (!state.user) {
        openAuthModal();
        showToast('Please sign in to view cart', 'error');
        return;
    }
    
    await loadCart();
    renderCart();
    document.getElementById('cartModal').classList.add('active');
}

function closeCart() {
    document.getElementById('cartModal').classList.remove('active');
}

function renderCart() {
    const cartItems = document.getElementById('cartItems');
    const cartTotal = document.getElementById('cartTotal');
    
    if (!state.cart.items || state.cart.items.length === 0) {
        cartItems.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">🛒</div>
                <h3>Your cart is empty</h3>
                <p>Start shopping to add items</p>
            </div>
        `;
        cartTotal.textContent = '$0.00';
        document.getElementById('checkoutBtn').disabled = true;
        return;
    }
    
    document.getElementById('checkoutBtn').disabled = false;
    
    cartItems.innerHTML = state.cart.items.map(item => `
        <div class="cart-item">
            <img src="${item.image}" alt="${item.name}" class="cart-item-image">
            <div class="cart-item-info">
                <h4 class="cart-item-name">${item.name}</h4>
                <p class="cart-item-price">$${item.price.toFixed(2)}</p>
                <div class="cart-item-controls">
                    <button class="qty-btn" onclick="updateCartQuantity(${item.id}, ${item.quantity - 1})">-</button>
                    <span class="cart-item-quantity">${item.quantity}</span>
                    <button class="qty-btn" onclick="updateCartQuantity(${item.id}, ${item.quantity + 1})">+</button>
                    <button class="remove-item-btn" onclick="removeFromCart(${item.id})">Remove</button>
                </div>
            </div>
        </div>
    `).join('');
    
    cartTotal.textContent = `$${state.cart.total.toFixed(2)}`;
}

async function updateCartQuantity(itemId, newQuantity) {
    showLoading();
    
    try {
        const response = await fetch(`${API_URL}/cart/${itemId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${state.token}`
            },
            body: JSON.stringify({ quantity: newQuantity })
        });
        
        if (response.ok) {
            await loadCart();
            renderCart();
        }
    } catch (error) {
        showToast('Failed to update cart', 'error');
    } finally {
        hideLoading();
    }
}

async function removeFromCart(itemId) {
    showLoading();
    
    try {
        const response = await fetch(`${API_URL}/cart/${itemId}`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${state.token}` }
        });
        
        if (response.ok) {
            await loadCart();
            renderCart();
            showToast('Item removed from cart');
        }
    } catch (error) {
        showToast('Failed to remove item', 'error');
    } finally {
        hideLoading();
    }
}

// ==================== CHECKOUT ====================

function openCheckoutModal() {
    if (!state.cart.items || state.cart.items.length === 0) {
        showToast('Your cart is empty', 'error');
        return;
    }
    
    // Pre-fill user info
    if (state.user) {
        document.getElementById('billingName').value = state.user.name;
        document.getElementById('billingEmail').value = state.user.email;
    }
    
    document.getElementById('checkoutSubtotal').textContent = `$${state.cart.total.toFixed(2)}`;
    document.getElementById('checkoutTotal').textContent = `$${state.cart.total.toFixed(2)}`;
    
    closeCart();
    document.getElementById('checkoutModal').classList.add('active');
}

function closeCheckoutModal() {
    document.getElementById('checkoutModal').classList.remove('active');
    document.getElementById('checkoutForm').reset();
}

async function handleCheckout(e) {
    e.preventDefault();
    showLoading();
    
    const billingInfo = {
        name: document.getElementById('billingName').value,
        email: document.getElementById('billingEmail').value,
        address: document.getElementById('billingAddress').value,
        city: document.getElementById('billingCity').value,
        postal: document.getElementById('billingPostal').value
    };
    
    const paymentMethod = {
        card_number: document.getElementById('cardNumber').value,
        expiry: document.getElementById('cardExpiry').value,
        cvv: document.getElementById('cardCVV').value
    };
    
    try {
        const response = await fetch(`${API_URL}/orders`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${state.token}`
            },
            body: JSON.stringify({
                billing_info: billingInfo,
                payment_method: paymentMethod
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            closeCheckoutModal();
            showOrderConfirmation(data);
            await loadCart();
        } else {
            showToast(data.message || 'Order failed', 'error');
        }
    } catch (error) {
        showToast('Network error. Please try again.', 'error');
    } finally {
        hideLoading();
    }
}

function showOrderConfirmation(orderData) {
    document.getElementById('transactionId').textContent = orderData.transaction_id;
    document.getElementById('orderTotal').textContent = `$${orderData.total.toFixed(2)}`;
    document.getElementById('orderConfirmModal').classList.add('active');
}

function closeOrderConfirmModal() {
    document.getElementById('orderConfirmModal').classList.remove('active');
}

// ==================== MODALS ====================

function openAuthModal() {
    document.getElementById('authModal').classList.add('active');
}

function closeAuthModal() {
    document.getElementById('authModal').classList.remove('active');
    document.getElementById('loginForm').reset();
    document.getElementById('registerForm').reset();
}

function switchToRegister() {
    document.getElementById('loginForm').style.display = 'none';
    document.getElementById('registerForm').style.display = 'block';
    document.getElementById('authModalTitle').textContent = 'Create Account';
}

function switchToLogin() {
    document.getElementById('loginForm').style.display = 'block';
    document.getElementById('registerForm').style.display = 'none';
    document.getElementById('authModalTitle').textContent = 'Sign In';
}

// ==================== UTILITIES ====================

function showLoading() {
    document.getElementById('loadingOverlay').classList.add('active');
}

function hideLoading() {
    document.getElementById('loadingOverlay').classList.remove('active');
}

function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.style.borderColor = type === 'success' ? '#4caf50' : '#f44336';
    toast.classList.add('active');
    
    setTimeout(() => {
        toast.classList.remove('active');
    }, 3000);
}

function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function formatCardNumber(e) {
    let value = e.target.value.replace(/\s/g, '');
    let formattedValue = value.match(/.{1,4}/g)?.join(' ') || value;
    e.target.value = formattedValue;
}

function formatExpiry(e) {
    let value = e.target.value.replace(/\D/g, '');
    if (value.length >= 2) {
        value = value.slice(0, 2) + '/' + value.slice(2, 4);
    }
    e.target.value = value;
}

// Close modals when clicking outside
document.addEventListener('click', (e) => {
    if (e.target.classList.contains('modal')) {
        e.target.classList.remove('active');
    }
});
