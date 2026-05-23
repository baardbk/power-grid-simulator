import pandapower as pp
import pandapower.networks as pn

def create_grid():
    net = pp.create_empty_network(name = 'BKK-22kV-simulator', f_hz = 50.0, sn_mva = 100)

    #Oppretter buss 1 og 2
    b_hv = pp.create_bus(net, vn_kv=132, name = 'Innmating')
    b_lv = pp.create_bus(net, vn_kv=22, name= 'Hovedstasjon')

    #Vindpark
    b_vind = pp.create_bus(net, vn_kv=22,name='Vindpark')

    #Understasjoner
    b_us1 = pp.create_bus(net, vn_kv=22,name='Understasjon 1')
    b_us2 = pp.create_bus(net, vn_kv=22,name='Understasjon 2')
    b_us3 = pp.create_bus(net, vn_kv=22,name='Understasjon 3')

    #Eksternt nett
    b_eks = pp.create_ext_grid(net, bus=b_hv, vm_pu=1.02, name='Eksternt nett')
    return net

if __name__ == "__main__":
    net = create_grid()
    print(net.bus)
    print(net.ext_grid)
