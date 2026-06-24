from twin.simulator import Simulator

sim = Simulator()

state = sim.run(
    current=2.21,
    voltage=2.45
)

print()

print('====== DIGITAL TWIN ======')

print(f'Current       : {state.current:.2f} A')
print(f'Voltage       : {state.voltage:.2f} V')
print(f'Power         : {state.power:.2f} W')
print(f'H2 Volume     : {state.hydrogen_rate:.2f} cm^3/min')
print(f'Efficiency    : {state.efficiency:.2f} %')
print(f'Health Score  : {state.health_score:.2f}')

print('==========================')
