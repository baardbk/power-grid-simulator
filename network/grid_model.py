import pandapower as pp
import pandapower.networks as pn

def create_grid():
    net = pp.create_empty_network(name = 'BKK-22kV-simulator', f_hz = 50.0, sn_mva = 100)

    # Oppretter buss 1 og 2
    b_hv = pp.create_bus(net, vn_kv=132, name = 'Innmating')
    b_lv = pp.create_bus(net, vn_kv=22, name= 'Hovedstasjon')

    # Vindpark
    b_vind = pp.create_bus(net, vn_kv=22,name='Vindpark')

    # Understasjoner
    b_us1 = pp.create_bus(net, vn_kv=22,name='Understasjon 1')
    b_us2 = pp.create_bus(net, vn_kv=22,name='Understasjon 2')
    b_us3 = pp.create_bus(net, vn_kv=22,name='Understasjon 3')

    # Eksternt nett
    #vm_pu satt til 1.02 for å kompensere for impedans, slik operatører gjør i realiteten
    b_eks = pp.create_ext_grid(net, bus=b_hv, vm_pu=1.02, name='Eksternt nett') 

    # Transformator 1
    # Kortslutningsspenning vk_percent satt til 12%. Altså 12% av nominell spenning
    # Kortslutnignsspenning er spenningen primærsiden må påtrykkes for å få strøm til å flyte på sekundærsiden.
    # Beskriver trafoens indre impedans: Høyere vk_percent betyr høyere spennignsfall under last
    # Begrenser kortslutnignsstrømmen: Høyere vk_percent fører til lavere kortslutningsstrøm
    pp.create_transformer_from_parameters(
    net,
    hv_bus=b_hv,
    lv_bus=b_lv,
    sn_mva=40,
    vn_hv_kv=132,
    vn_lv_kv=22,
    vkr_percent=0.5,
    vk_percent=12,
    pfe_kw=30,
    i0_percent=0.1,
    name="T1"
    )   

    return net

    


if __name__ == "__main__":
    net = create_grid()
    print(net.bus)
    print(net.ext_grid)
