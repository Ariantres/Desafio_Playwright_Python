import re
import time
import random
import pytest
import sys
from playwright.sync_api import Page, expect,Playwright, sync_playwright
from funciones import Funciones_Globales

ruta="Imagenes/Desafio/"

def test_login_exitoso(set_up_swag):
    page = set_up_swag
    F = Funciones_Globales(page)

    # Ingresar usuario y contraseña correctos
    
    F.Texto_img("[data-test='username']", "standard_user",ruta+"1.1) username.png")
    F.Texto_img("[data-test='password']", "secret_sauce",ruta+"1.2) password.png")
    F.Click_img("[data-test='login-button']",ruta+"1.3) click_button.png")

    # Validación
    F.Validar_texto_img("//span[@class='title']", "Products",ruta+"1.4) validar_texto.png")

def test_login_error_usuario_bloqueado(set_up_swag):
    page = set_up_swag
    F = Funciones_Globales(page)

    # Usuario incorrecto (locked)
    F.Texto_img("[data-test='username']", "locked_out_user",ruta+"2.1) username.png")
    F.Texto_img("[data-test='password']", "secret_sauce",ruta+"2.2) password.png")
    F.Click_img("[data-test='login-button']",ruta+"2.3) click_button.png")

    # Validar mensaje de error
    F.Validar_texto_img(
        "[data-test='error']",
        "Epic sadface: Sorry, this user has been locked out.",
        ruta+"2.4) validar_texto.png"
    )
    
def test_agregar_y_eliminar_del_carrito(set_up_swag):
    page = set_up_swag
    F = Funciones_Globales(page)

    # --- Login ---
    F.Texto_img("[data-test='username']", "standard_user",ruta+"3.1) username.png")
    F.Texto_img("[data-test='password']", "secret_sauce",ruta+"3.2) password.png")
    F.Click_img("[data-test='login-button']",ruta+"3.3) click_login.png")
    F.Esperar(1)   # Pequeña pausa antes de ver la lista de productos

    # --- Agregar producto ---
    F.Click_img("[data-test='add-to-cart-sauce-labs-backpack']",ruta+"3.4) click_agregar_producto.png")
    F.Esperar(1)   # Pausa para ver el botón convertirse en "Remove"

    # Validar contador del carrito = 1
    F.Validar_texto_img(".shopping_cart_badge", "1",ruta+"3.5) validar_carrito_1.png")
    F.Esperar(1)   # Pausa para ver el carrito con el badge

    # --- Eliminar producto ---
    F.Click_img("[data-test='remove-sauce-labs-backpack']",ruta+"3.6) click_eliminar_producto.png")
    F.Esperar(1)   # Pausa para ver desaparecer el badge

    # Validar que el contador del carrito ya no aparece
    assert not page.locator(".shopping_cart_badge").is_visible()
    F.Validar_no_visible_img(".shopping_cart_badge", ruta+"3.7) validar_carrito_0.png")
    F.Esperar(1)  # Pequeña pausa final
    
    
   