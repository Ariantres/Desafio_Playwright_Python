import pytest
import os
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def set_up_swag(request):
    # Crear carpeta para videos
    os.makedirs("Videos/Desafio", exist_ok=True)
    
    # Iniciar Playwright
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False, slow_mo=500)
    
    # Crear contexto CON grabación de video
    context = browser.new_context(
        record_video_dir="Videos/Desafio",
        record_video_size={"width": 1920, "height": 1080}
    )
    
    page = context.new_page()
    page.goto("https://www.saucedemo.com/")
    
    yield page
    
    # Guardar video
    page.close()
    context.close()
    
    # Renombrar video limpiando el nombre
    video_path = page.video.path()
    test_name = request.node.name.replace("Desafiotest_", "test_")
    new_name = f"Videos/Desafio/{test_name}.webm"
    
    if os.path.exists(video_path):
        os.rename(video_path, new_name)
        print(f"\n✅ Video: {new_name}")
    
    browser.close()
    playwright.stop()
