from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name="index"),
    path('home', views.dashboard, name="home"),
    path('dashboard', views.dashboard, name="dashboard"),

    # Functional Components
    path('orders', views.orders, name="orders"),
    path('add-order', views.add_order, name="add-order"),

    path('products', views.products, name="products"),
    path('create-product', views.create_product, name="create-product"),
    path('edit-product', views.edit_product, name="edit-product"),
    path('delete-product', views.delete_product, name="delete-product"),
    path('get-product', views.get_product, name="get-product"),
    path('get-products', views.get_products, name="get-products"),
    path('search-product', views.search_product, name="search-product"),

    path('categories', views.categories, name="categories"),
    path('create-category', views.create_category, name="create-category"),
    path('get-category', views.get_category, name="get-category"),
    path('get-categories', views.get_categories, name="get-categories"),
    path('edit-category', views.edit_category, name="edit-category"),
    path('delete-category', views.delete_category, name="delete-category"),

    # Components
    path('index', views.index, name="index"),
    path('cp_datetime', views.cp_datetime, name="cp_datetime"),
    path('cp_bstoggle', views.cp_bstoggle, name="cp_bstoggle"),
    path('ui_typography', views.ui_typography, name="ui_typography"),
    path('ui_colors', views.ui_colors, name="ui_colors"),
    path('ui_fontawesome', views.ui_fontawesome, name="ui_fontawesome"),
    path('ui_themify', views.ui_themify, name="ui_themify"),
    path('ui_buttons', views.ui_buttons, name="ui_buttons"),
    path('ui_cards', views.ui_cards, name="ui_cards"),
    path('ui_modals', views.ui_modals, name="ui_modals"),
    path('ui_toastr', views.ui_toastr, name="ui_toastr"),
    path('tb_basic', views.tb_basic, name="tb_basic"),
    path('tb_datatables', views.tb_datatables, name="tb_datatables"),
    path('fm_control', views.fm_control, name="fm_control"),
    path('fm_ckeditor_classic', views.fm_ckeditor_classic, name="fm_ckeditor_classic"),
    path('fm_ckeditor_balloon', views.fm_ckeditor_balloon, name="fm_ckeditor_balloon"),
    path('fm_ckeditor_block', views.fm_ckeditor_block, name="fm_ckeditor_block"),
    path('fm_ckeditor_inline', views.fm_ckeditor_inline, name="fm_ckeditor_inline"),
    path('fm_ckeditor_document', views.fm_ckeditor_document, name="fm_ckeditor_document"),
    path('ch_apexcharts', views.ch_apexcharts, name="ch_apexcharts"),
    path('pg_login', views.pg_login, name="pg_login"),
    path('documentation', views.documentation, name="documentation"),
]