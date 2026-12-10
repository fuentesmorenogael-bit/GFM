import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer


async def pulso_btn(dut, mask):
    dut.uio_in.value = 0
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)
    dut.uio_in.value = mask
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)
    dut.uio_in.value = 0
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)


def check_estado(dut, ocupados_esp):
    disp_esp = 8 - ocupados_esp
    leds_esp = (1 << ocupados_esp) - 1
    assert (int(dut.uo_out.value) & 0xFF) == leds_esp, (
        f"Fallo LEDs ocupados={ocupados_esp}: esperado {leds_esp:08b}, "
        f"obtenido {int(dut.uo_out.value) & 0xFF:08b}"
    )
    uio_val = int(dut.uio_out.value) & 0xFF
    assert (uio_val & 0x0F) == ocupados_esp, f"Esperado ocupados={ocupados_esp}, obtenido {uio_val & 0x0F}"
    assert ((uio_val >> 4) & 0x0F) == disp_esp, f"Esperado disponibles={disp_esp}, obtenido {(uio_val >> 4) & 0x0F}"


@cocotb.test()
async def test_estacionamiento(dut):
    clock = Clock(dut.clk, 100, units="ns")
    cocotb.start_soon(clock.start())

    dut.ena.value = 1
    dut.rst_n.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    await Timer(300, units="ns")
    dut.rst_n.value = 1
    await RisingEdge(dut.clk)
    await RisingEdge(dut.clk)

    check_estado(dut, 0)

    # Intentar restar en 0 no debe bajar de 0
    await pulso_btn(dut, 0b010)
    check_estado(dut, 0)

    # Entradas hasta 5 vehículos y luego hasta 8
    for _ in range(5):
        await pulso_btn(dut, 0b001)
    check_estado(dut, 5)

    for _ in range(5):  # Intenta superar 8
        await pulso_btn(dut, 0b001)
    check_estado(dut, 8)

    # Pulsación simultánea BTN0 + BTN1 no cambia el contador
    await pulso_btn(dut, 0b011)
    check_estado(dut, 8)

    # Salida de 2 vehículos -> queda en 6 ocupados y 2 disponibles
    await pulso_btn(dut, 0b010)
    await pulso_btn(dut, 0b010)
    check_estado(dut, 6)

    # Reinicio con BTN2 -> vuelve a 0 ocupados y 8 disponibles
    await pulso_btn(dut, 0b100)
    check_estado(dut, 0)

 
