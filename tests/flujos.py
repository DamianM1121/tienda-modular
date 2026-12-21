"""Recorre los flujos principales y verifica que los módulos queden conectados."""
import pathlib
from playwright.sync_api import sync_playwright

URL = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 860})
    errores = []
    pg.on("pageerror", lambda e: errores.append(str(e)))
    pg.goto(URL, wait_until="domcontentloaded")
    ir = lambda v: pg.click(f"nav [data-i={v}]")
    st = lambda: pg.evaluate("JSON.parse(localStorage.getItem('tienda-modular'))")

    ir("ventas")
    pg.locator("main button.card").nth(2).click()
    pg.click("#fpos .bt.p")
    s = st()
    assert s["ventas"][0]["est"] == "cobrada" and s["mov"][0]["q"] == -1, "la venta descuenta stock"

    ir("compras")
    pg.click("[data-a=cpedir]")
    pg.click("[data-a=crecibir]")
    s = st()
    assert s["rem"][0]["tipo"] == "entrada" and s["mov"][0]["q"] > 0, "la compra genera remito y suma stock"

    ir("mesas")
    pg.click("[data-a=mclose]")
    pg.click("#fmclose .bt.p")
    assert st()["ventas"][0]["org"] == "Mesa 2", "la mesa genera la venta"

    ir("propuestas")
    n = len(st()["prod"])
    pg.click("[data-a=itest]")
    pg.locator("[data-a=ipub]").first.click()
    assert len(st()["prod"]) == n + 1, "la propuesta crea el producto"

    ir("modulos")
    pg.select_option("#l-est", "vencida")
    ir("ventas")
    n = len(st()["ventas"])
    pg.locator("main button.card").first.click()
    pg.click("#fpos .bt.p")
    assert len(st()["ventas"]) == n, "la licencia vencida bloquea cambios"

    assert not errores, errores
    print("Todo en orden")
    b.close()
