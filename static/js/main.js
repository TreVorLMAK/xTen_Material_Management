// Main JavaScript file for Construction Management System

document.addEventListener('DOMContentLoaded', function() {
    
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
    
    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);
    
    // Form validation enhancement
    var forms = document.querySelectorAll('.needs-validation');
    Array.prototype.slice.call(forms).forEach(function (form) {
        form.addEventListener('submit', function (event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });
    
    // Material search form enhancement
    var searchForm = document.querySelector('#searchForm');
    if (searchForm) {
        var searchInputs = searchForm.querySelectorAll('input, select');
        searchInputs.forEach(function(input) {
            input.addEventListener('change', function() {
                searchForm.submit();
            });
        });
    }
    
    // Transaction form enhancement
    var transactionForm = document.querySelector('#transactionForm');
    if (transactionForm) {
        var quantityInput = transactionForm.querySelector('#id_quantity');
        var unitPriceInput = transactionForm.querySelector('#id_unit_price');
        var totalAmountDisplay = document.createElement('div');
        totalAmountDisplay.className = 'form-text text-success fw-bold';
        totalAmountDisplay.innerHTML = 'Total Amount: <span id="totalAmount">$0.00</span>';
        
        if (quantityInput && unitPriceInput) {
            var parentDiv = unitPriceInput.parentElement.parentElement;
            parentDiv.appendChild(totalAmountDisplay);
            
            function calculateTotal() {
                var quantity = parseFloat(quantityInput.value) || 0;
                var unitPrice = parseFloat(unitPriceInput.value) || 0;
                var total = quantity * unitPrice;
                document.getElementById('totalAmount').textContent = '$' + total.toFixed(2);
            }
            
            quantityInput.addEventListener('input', calculateTotal);
            unitPriceInput.addEventListener('input', calculateTotal);
            
            // Initial calculation
            calculateTotal();
        }
    }
    
    // Material stock level indicators
    var stockLevels = document.querySelectorAll('.stock-level');
    stockLevels.forEach(function(level) {
        var value = parseFloat(level.textContent);
        var minLevel = parseFloat(level.dataset.minLevel || 0);
        
        if (value <= 0) {
            level.classList.add('text-danger', 'fw-bold');
        } else if (value <= minLevel) {
            level.classList.add('text-warning', 'fw-bold');
        } else {
            level.classList.add('text-success');
        }
    });
    
    // Confirm delete functionality
    var deleteButtons = document.querySelectorAll('.btn-delete');
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });
    
    // Table row highlighting
    var tableRows = document.querySelectorAll('.table-hover tbody tr');
    tableRows.forEach(function(row) {
        row.addEventListener('click', function() {
            // Remove highlight from other rows
            tableRows.forEach(function(r) {
                r.classList.remove('table-active');
            });
            // Add highlight to clicked row
            this.classList.add('table-active');
        });
    });
    
    // Search functionality enhancement
    var searchInput = document.querySelector('#searchInput');
    if (searchInput) {
        var searchTimeout;
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(function() {
                // Auto-submit search after 500ms of no typing
                var searchForm = document.querySelector('#searchForm');
                if (searchForm) {
                    searchForm.submit();
                }
            }, 500);
        });
    }
    
    // Material category filtering
    var categoryFilter = document.querySelector('#categoryFilter');
    if (categoryFilter) {
        categoryFilter.addEventListener('change', function() {
            var searchForm = document.querySelector('#searchForm');
            if (searchForm) {
                searchForm.submit();
            }
        });
    }
    
    // Transaction type filtering
    var transactionTypeFilter = document.querySelector('#transactionTypeFilter');
    if (transactionTypeFilter) {
        transactionTypeFilter.addEventListener('change', function() {
            var searchForm = document.querySelector('#searchForm');
            if (searchForm) {
                searchForm.submit();
            }
        });
    }
    
    // Price range validation
    var minPriceInput = document.querySelector('#minPrice');
    var maxPriceInput = document.querySelector('#maxPrice');
    if (minPriceInput && maxPriceInput) {
        function validatePriceRange() {
            var minPrice = parseFloat(minPriceInput.value) || 0;
            var maxPrice = parseFloat(maxPriceInput.value) || 0;
            
            if (maxPrice > 0 && minPrice > maxPrice) {
                maxPriceInput.setCustomValidity('Maximum price must be greater than minimum price');
            } else {
                maxPriceInput.setCustomValidity('');
            }
        }
        
        minPriceInput.addEventListener('input', validatePriceRange);
        maxPriceInput.addEventListener('input', validatePriceRange);
    }
    
    // Stock level alerts
    function checkStockLevels() {
        var lowStockItems = document.querySelectorAll('.stock-warning');
        if (lowStockItems.length > 0) {
            var alertDiv = document.createElement('div');
            alertDiv.className = 'alert alert-warning alert-dismissible fade show';
            alertDiv.innerHTML = `
                <i class="bi bi-exclamation-triangle"></i>
                <strong>Low Stock Alert:</strong> ${lowStockItems.length} material(s) are running low on stock.
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
            `;
            
            var container = document.querySelector('.container');
            if (container) {
                container.insertBefore(alertDiv, container.firstChild);
            }
        }
    }
    
    // Run stock level check on page load
    checkStockLevels();
    
    // Export functionality (placeholder)
    var exportButtons = document.querySelectorAll('.btn-export');
    exportButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            alert('Export functionality will be implemented in future versions.');
        });
    });
    
    // Print functionality
    var printButtons = document.querySelectorAll('.btn-print');
    printButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            window.print();
        });
    });
    
    // Responsive table enhancement
    function enhanceResponsiveTables() {
        var tables = document.querySelectorAll('.table-responsive');
        tables.forEach(function(table) {
            if (table.scrollWidth > table.clientWidth) {
                table.classList.add('has-scroll');
            }
        });
    }
    
    // Run on page load and window resize
    enhanceResponsiveTables();
    window.addEventListener('resize', enhanceResponsiveTables);
    
    // Loading states for forms
    var forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function() {
            var submitButton = form.querySelector('button[type="submit"]');
            if (submitButton) {
                submitButton.disabled = true;
                submitButton.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';
            }
        });
    });
    
    // Auto-save draft functionality (placeholder)
    var textAreas = document.querySelectorAll('textarea');
    textAreas.forEach(function(textarea) {
        var saveTimeout;
        textarea.addEventListener('input', function() {
            clearTimeout(saveTimeout);
            saveTimeout = setTimeout(function() {
                // Auto-save draft after 2 seconds of no typing
                console.log('Draft saved automatically');
            }, 2000);
        });
    });
    
    // Keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // Ctrl/Cmd + S to save forms
        if ((e.ctrlKey || e.metaKey) && e.key === 's') {
            e.preventDefault();
            var activeForm = document.querySelector('form:focus-within');
            if (activeForm) {
                activeForm.submit();
            }
        }
        
        // Ctrl/Cmd + F to focus search
        if ((e.ctrlKey || e.metaKey) && e.key === 'f') {
            e.preventDefault();
            var searchInput = document.querySelector('#searchInput');
            if (searchInput) {
                searchInput.focus();
            }
        }
        
        // Escape to close modals
        if (e.key === 'Escape') {
            var openModals = document.querySelectorAll('.modal.show');
            openModals.forEach(function(modal) {
                var modalInstance = bootstrap.Modal.getInstance(modal);
                if (modalInstance) {
                    modalInstance.hide();
                }
            });
        }
    });
    
    // Performance optimization: Lazy load images
    var images = document.querySelectorAll('img[data-src]');
    if ('IntersectionObserver' in window) {
        var imageObserver = new IntersectionObserver(function(entries, observer) {
            entries.forEach(function(entry) {
                if (entry.isIntersecting) {
                    var img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy');
                    imageObserver.unobserve(img);
                }
            });
        });
        
        images.forEach(function(img) {
            imageObserver.observe(img);
        });
    }
    
    // Console welcome message
    console.log('%c🏗️ Construction Management System', 'color: #0d6efd; font-size: 20px; font-weight: bold;');
    console.log('%cBuilt with Django & Django Ledger', 'color: #6c757d; font-size: 14px;');
    console.log('%cVersion 1.0.0', 'color: #198754; font-size: 12px;');
});
