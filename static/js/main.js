function csrf_token(){
    return $('input[name="csrfmiddlewaretoken"]').val()
}

function handleFormSubmit(event) {
    event.preventDefault();
    var form = event.target;
    $.ajax({
        url: form.action,
        type: form.method,
        data: $(form).serialize(),
        success: function(response) {
            onOrderResponse(event.target.id, response);
        },
        error: function(xhr) {
            onOrderResponse(xhr.responseText);
        }
    });
    $('#' + event.target.id).modal('hide')
}
function onOrderResponse(id, response) {
    notify(response.status, response.message);
    if (id === "editCategory" || id === "createCategory" || id === "deleteCategory"){
        loadCategory(id)
    } else if (id === "editProduct" || id === "createProduct" || id === "deleteProduct"){
        loadProducts(id)
    }
}
function editCategory(id){
    $.ajax({
        url: "/get-category?id=" + id,
        type: "GET",
        success: function(response) {
            $('#editCategory').modal('show');
            $('#editCategory input[name="edit-category-id"]').val(id);
            $('#editCategory input[name="edit-category-name"]').val(response.name);
        },
        error: function(xhr) {
            onOrderResponse(xhr.responseText);
        }
    })
}
function deleteCategory(id){
    $.ajax({
        url: "/delete-category",
        type: "DELETE",
        headers: {
            "X-CSRFToken": csrf_token()
        },
        data: JSON.stringify({ "id": id }),
        contentType: "application/json",
        success: function(response) {
            onOrderResponse("deleteCategory", response);
        },
        error: function(xhr) {
            onOrderResponse("deleteCategory", xhr.responseText);
        }
    });
}

function loadCategory(id){
    $.ajax({
        url: "/get-categories",
        type: "GET",
        success: function(response) {
            // Clear the category table body
            $('#categories-data').empty();
            // Assuming response is an array of category objects
            response['categories'].forEach(function(category) {
                var row = `
                    <tr>
                        <td>${category.name}</td>
                        <td style="text-align: center;">
                            <button type="button" class="btn btn-primary" id="${category.id}" onclick="editCategory(this.id)" title="Edit">
                                <i class="ti-pencil"></i>
                            </button>
                            <button type="button" class="ml-2 btn btn-danger" id="${category.id}" onclick="deleteCategory(this.id)" title="Delete">
                                <i class="ti-trash"></i>
                            </button>
                        </td>
                    </tr>
                `;
                $('#categories-data').append(row);
            });
        },
        error: function(xhr) {
            onOrderResponse(xhr.responseText);
        }
    })
}

let selectedCategoryId = null;

// Search as you type
function handleProductSearch(val) {
    let query = val.trim();
    console.log(query)
    if (query.length < 2) {
        $("#productList").hide();
        return;
    }

    $.get("/search-product", { q: query }, function(data) {
        let list = $("#productList").empty();
        // $("#productList").css('display', 'block');
        console.log(data)
        if (data.length > 0) {
            data.forEach(product => {
                console.log(product.name)
                list.append(`<li class="list-group-item list-group-item-action" id="${product.id}" onclick="selectProduct(this.id, ${product.price})" data-id="${product.id}">${product.name}</li>`);
            });
            list.show();
        } else {
            list.hide();
        }
    });
};

// Select category
function selectProduct(id, price) {
    $("#productSearch").val($("#"+id).text());
    $("#selectedProduct").val(id);
    $("#productList").hide();
    $("#span-product-price").text(price)
    $("#deleteBtn").prop("disabled", false);
    $("#order-price").text($("#order-quantity").val()*price)
};

function updatePrice(){
    $("#order-price").text($("#order-quantity").val()*$("#span-product-price").text())
}


function editProduct(id){
    $.ajax({
        url: "/get-product?id=" + id,
        type: "GET",
        success: function(response) {
            $('#editProduct').modal('show');
            $('#editProduct input[name="edit-product-id"]').val(id);
            $('#editProduct input[name="edit-product-name"]').val(response.name);
            $('#editProduct input[name="edit-product-price"]').val(response.price);
            $('#editProduct input[name="edit-product-quantity"]').val(response.quantity);
            // Set the category select to the product's category_id
            $('#edit-product-category').val(response.category_id);
        },
        error: function(xhr) {
            onOrderResponse(xhr.responseText);
        }
    })
}

function deleteProduct(id){
    $.ajax({
        url: "/delete-product",
        type: "DELETE",
        headers: {
            "X-CSRFToken": csrf_token()
        },
        data: JSON.stringify({ "id": id }),
        contentType: "application/json",
        success: function(response) {
            onOrderResponse("deleteProduct", response);
        },
        error: function(xhr) {
            onOrderResponse("deleteProduct", xhr.responseText);
        }
    });
}

function loadProducts(id){
    $.ajax({
        url: "/get-products",
        type: "GET",
        success: function(response) {
            // Clear the product table body
            $('#products-data').empty();
            // Assuming response is an array of product objects
            response['products'].forEach(function(product) {
                var row = `
                    <tr>
                        <td>${product.name}</td>
                        <td>${product.category}</td>
                        <td>${product.price}</td>
                        <td>${product.quantity}</td>
                        <td style="text-align: center;">
                            <button type="button" class="btn btn-primary" id="${product.id}" onclick="editProduct(this.id)" title="Edit">
                                <i class="ti-pencil"></i>
                            </button>
                            <button type="button" class="ml-2 btn btn-danger" id="${product.id}" onclick="deleteProduct(this.id)" title="Delete">
                                <i class="ti-trash"></i>
                            </button>
                        </td>
                    </tr>
                `;
                $('#products-data').append(row);
            });
        },
        error: function(xhr) {
            onOrderResponse(xhr.responseText);
        }
    })
}