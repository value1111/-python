import schemdraw
import schemdraw.elements as elm

with schemdraw.Drawing() as d:
    d.config(unit=2.2)

    # 先放置三极管
    t = elm.BjtNpn().right().label('T')
    d += t

    # 集电极 → R3 → +VCC
    d += elm.Line().at(t.collector).up()
    d += elm.Resistor().up().label('R3')
    d += elm.Line().up().label('+VCC', 'left')

    # 发射极 → GND
    d += elm.Line().at(t.emitter).down()
    d += elm.Ground().label('GND')

    # 基极 → R2 → R1，R1左端悬空
    d += elm.Resistor().at(t.base).left().label('R2')
    d += elm.Resistor().left().label('R1')
    d += elm.Line().left().length(0.7).label('悬空', 'top', color='red')

    # C1、C2开路，独立画在下方，不接入电路
    d.move(0, -4)
    d += elm.Capacitor().right().label('C1 开路', 'top', color='red')
    d += elm.Open()

    d.move(3, 0)
    d += elm.Capacitor().right().label('C2 开路', 'top', color='red')
    d += elm.Open()

    # 取消下面注释就可以导出图片
    # d.save("npn_circuit.png")
