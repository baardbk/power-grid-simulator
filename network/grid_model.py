import pandapower as pp
import pandapower.networks as pn

def create_grid():
    net = pp.create_empty_network(name = 'Grid-22kV-simulator', f_hz = 50.0, sn_mva = 100)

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

    # Transformator 1 - mellom b_hv og b_lv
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

    # linje 1
    pp.create_line_from_parameters(
    net,
    from_bus=b_lv,
    to_bus=b_us1,
    length_km=5,
    r_ohm_per_km=0.2,
    x_ohm_per_km=0.1,
    c_nf_per_km=10,
    max_i_ka=0.7,
    name="L1"
)
        # linje 2
    pp.create_line_from_parameters(
    net,
    from_bus=b_us1,
    to_bus=b_us2,
    length_km=8,
    r_ohm_per_km=0.2,
    x_ohm_per_km=0.1,
    c_nf_per_km=10,
    max_i_ka=0.5,
    name="L2"
)
        # linje 3
    pp.create_line_from_parameters(
    net,
    from_bus=b_us2,
    to_bus=b_us3,
    length_km=6,
    r_ohm_per_km=0.2,
    x_ohm_per_km=0.1,
    c_nf_per_km=10,
    max_i_ka=0.3,
    name="L3"
)
        # linje 4
    pp.create_line_from_parameters(
    net,
    from_bus=b_lv,
    to_bus=b_vind,
    length_km=12,
    r_ohm_per_km=0.2,
    x_ohm_per_km=0.1,
    c_nf_per_km=10,
    max_i_ka=0.3,
    name="L4"
)
    # laster
    pp.create_load(net, bus=b_us1, p_mw=5, q_mvar=1.5, name="Last på Understasjon 1")
    pp.create_load(net, bus=b_us2, p_mw=8, q_mvar=2, name="Last på Understasjon 2")
    pp.create_load(net, bus=b_us3, p_mw=4, q_mvar=1, name="Last på Understasjon 3")

    # vindpark
    # modellert som en PV-buss (forenkling fra realiteten, da moderne vindturbiner kan 
    # levere eller absorbere Q innenfor visse grenser)
    pp.create_sgen(net, bus=b_vind, p_mw=6, q_mvar=0.0, name="Vindpark")

    return net

def apply_fault(net, bus_idx, fault_impedance_ohm=0.01):
    pp.create_load(net, bus=bus_idx, p_mw=20, q_mvar=0, name="Kortslutning")
    return net


if __name__ == "__main__":
    net = create_grid()
    pp.runpp(net)
    print(net.res_bus[["vm_pu", "va_degree"]])
    print(net.res_ext_grid)


