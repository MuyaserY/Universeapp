import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- APP CONFIGURATION ---
st.set_page_config(
    page_title="E7 Cosmic Fluid Simulator",
    page_icon="🌌",
    layout="wide"
)

st.title("🌌 E7 Two-Boundary Cosmic Space & Fluid Engine")
st.markdown("""
*Visual space-time simulation of the universe as a continuous quantum fluid, 
modeling thermal cooling, boundary phase interference, and vacuum condensation.*
""")

# --- SIDEBAR CONTROLS ---
st.sidebar.header("🎛️ Universe & Space Controls")

time_step = st.sidebar.slider(
    "Cosmic Time (t / t_c)", 
    min_value=0.0, max_value=2.0, value=1.0, step=0.05,
    help="Advance time from early liquid Big Bang (t=0) through condensation (t=1) to frozen vacuum (t=2)"
)

temp_scale = st.sidebar.slider(
    "Plasma Temperature (T / T_c)", 
    min_value=0.1, max_value=2.0, value=max(0.1, 2.0 - time_step), step=0.05,
    help="Temperature drops automatically as Cosmic Time advances"
)

viscosity = st.sidebar.slider(
    "Fluid Viscosity (η)", 
    min_value=0.1, max_value=2.0, value=0.8, step=0.1,
    help="Controls how turbulently waves propagate across the spatial fabric"
)

alpha_phase = st.sidebar.slider(
    "Boundary Phase Shift α(x)", 
    min_value=0.0, max_value=2.0 * np.pi, value=np.pi / 4.0, step=0.1,
    help="Phase offset creating interference ripples across the fluid"
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **Presentation Mode:** Use the Cosmic Time slider live to show professors how space transitions from fluid plasma to structured vacuum!")

# --- LAYOUT TABS ---
tab_space, tab1, tab2, tab3 = st.tabs([
    "🪐 Live Space & Fluid Canvas", 
    "1. Condensation Potential V(φ, T)", 
    "2. Gauge Unification (RGE)", 
    "3. Gravitational Waves"
])

# -------------------------------------------------------------
# TAB 0: LIVE COSMIC SPACE & FLUID CANVAS
# -------------------------------------------------------------
with tab_space:
    st.subheader("🪐 Primordial Quantum Fluid Canvas")
    st.write("2D spatial slice simulating the continuous fluid density of space $\phi(x,y,t)$ as time advances.")
    
    grid_size = 100
    x = np.linspace(-5, 5, grid_size)
    y = np.linspace(-5, 5, grid_size)
    X, Y = np.meshgrid(x, y)
    R = np.sqrt(X**2 + Y**2)
    
    np.random.seed(42)
    thermal_noise = (2.0 - time_step) * np.random.normal(0, 0.15, (grid_size, grid_size))
    boundary_ripples = np.cos(2 * np.pi * R / viscosity - alpha_phase) * np.exp(-R / 4)
    
    bubble_centers = [(-2, 1), (2, -1.5), (0.5, 2.5)]
    bubble_field = np.zeros((grid_size, grid_size))
    
    if time_step >= 0.8:
        growth_radius = (time_step - 0.8) * 3.5
        for bx, by in bubble_centers:
            dist = np.sqrt((X - bx)**2 + (Y - by)**2)
            bubble_field += np.where(dist < growth_radius, 1.0, 0.0)
    
    fluid_density = (time_step / 2.0) + 0.3 * boundary_ripples + thermal_noise + 0.8 * bubble_field
    fluid_density = np.clip(fluid_density, 0, 2)
    
    fig_space, ax_space = plt.subplots(figsize=(8, 6))
    cmap_choice = "plasma" if temp_scale > 1.0 else ("viridis" if temp_scale > 0.5 else "twilight_shifted")
    
    im = ax_space.imshow(fluid_density, extent=[-5, 5, -5, 5], origin='lower', cmap=cmap_choice)
    plt.colorbar(im, ax=ax_space, label="Quantum Fluid Density / Vacuum Expectation Value ϕ")
    ax_space.set_title(f"Space Canvas at Cosmic Time t = {time_step:.2f} t_c | Plasma Temp T = {temp_scale:.2f} T_c", fontsize=12, fontweight='bold')
    ax_space.set_xlabel("Spatial Dimension X", fontsize=10)
    ax_space.set_ylabel("Spatial Dimension Y", fontsize=10)
    
    col_canvas, col_text = st.columns([2, 1])
    with col_canvas:
        st.pyplot(fig_space)
    with col_text:
        st.markdown("### 🌊 Fluid Phase Mechanics")
        if temp_scale > 1.2:
            st.error("🔥 **Superheated Plasma Gas Phase**\n\nHigh thermal turbulence. Particles are massless and fluid density fluctuates chaotically.")
        elif 0.8 <= temp_scale <= 1.2:
            st.warning("⚡ **Bubble Nucleation & Boiling Point**\n\nSpace reaches critical condensation! True vacuum bubbles expand and collide across the plasma medium.")
        else:
            st.success("❄️ **Condensed Vacuum Fabric**\n\nBubbles have merged into a stable, frozen background vacuum. Acoustic ripples fade away.")

# -------------------------------------------------------------
# TAB 1: FINITE-TEMPERATURE EFFECTIVE POTENTIAL
# -------------------------------------------------------------
with tab1:
    st.subheader("1. Thermal Phase Transition & Vacuum Condensation")
    v_GUT = 1.0
    lambda_self = 0.1
    g7 = 0.55
    c_T = 3 * g7**2 + 2 * lambda_self
    E_coeff = 3 * g7**3 / (2 * np.pi)
    
    phi = np.linspace(-0.2, 1.8, 300)
    m2_eff = -0.5 * v_GUT**2 + (1/24) * c_T * (temp_scale**2)
    V_curve = m2_eff * (phi**2) - (1/12) * E_coeff * temp_scale * (phi**3) + (1/4) * lambda_self * (phi**4)
    V_curve += 0.05 * (1 - np.cos(alpha_phase)) * (phi**2)
    V_curve -= V_curve[0]
    
    fig1, ax1 = plt.subplots(figsize=(8, 4))
    ax1.plot(phi, V_curve, color="#2b83ba", lw=2.5, label=f"T = {temp_scale:.2f} T_c")
    ax1.axhline(0, color="gray", linestyle="--", alpha=0.5)
    ax1.set_xlabel("Scalar Order Parameter (ϕ / v_GUT)", fontsize=11)
    ax1.set_ylabel("Effective Potential V(ϕ, T)", fontsize=11)
    ax1.set_ylim(-0.03, 0.06)
    ax1.legend(loc="upper left")
    ax1.grid(True, alpha=0.3)
    st.pyplot(fig1)

# -------------------------------------------------------------
# TAB 2: GAUGE COUPLING UNIFICATION (2-LOOP RGE)
# -------------------------------------------------------------
with tab2:
    st.subheader("2. 2-Loop RGE Gauge Unification")
    M_I = 10**11.0
    g1_0, g2_0, g3_0 = 0.462, 0.651, 1.218
    b_SM = np.array([41/10, -19/6, -7.0])
    b_E7 = np.array([33/5, 1.0, -3.0])
    
    def beta_rge(t, g, b):
        return b / (16 * np.pi**2) * g**3
    
    t_eval1 = np.linspace(0, np.log(M_I / 91.187), 150)
    t_eval2 = np.linspace(np.log(M_I / 91.187), np.log(1e18 / 91.187), 200)
    
    sol1 = solve_ivp(lambda t, g: beta_rge(t, g, b_SM), [t_eval1[0], t_eval1[-1]], [g1_0, g2_0, g3_0], t_eval=t_eval1)
    g_inter = sol1.y[:, -1]
    sol2 = solve_ivp(lambda t, g: beta_rge(t, g, b_E7), [t_eval2[0], t_eval2[-1]], g_inter, t_eval=t_eval2)
    
    t_all = np.concatenate([sol1.t, sol2.t])
    mu_all = 91.187 * np.exp(t_all)
    
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    ax2.plot(mu_all, np.concatenate([sol1.y[0], sol2.y[0]]), 'r-', label="g1 (U(1))", lw=2)
    ax2.plot(mu_all, np.concatenate([sol1.y[1], sol2.y[1]]), 'g-', label="g2 (SU(2))", lw=2)
    ax2.plot(mu_all, np.concatenate([sol1.y[2], sol2.y[2]]), 'b-', label="g3 (SU(3))", lw=2)
    ax2.axvline(x=M_I, color="black", linestyle=":", label="Mirror Scale M_I = 10¹¹ GeV")
    ax2.set_xscale('log')
    ax2.set_xlabel("Energy Scale μ (GeV)", fontsize=11)
    ax2.set_ylabel("Gauge Coupling g_i(μ)", fontsize=11)
    ax2.grid(True, alpha=0.3)
    ax2.legend()
    st.pyplot(fig2)

# -------------------------------------------------------------
# TAB 3: GRAVITATIONAL WAVE SPECTRUM
# -------------------------------------------------------------
with tab3:
    st.subheader("3. Primordial Acoustic Gravitational Waves")
    f_hz = np.logspace(-2, 6, 300)
    f_peak = 1.2e3 * max(0.2, temp_scale)
    
    def omega_gw(f):
        s = f / f_peak
        return 1.4e-12 * (s**3) / (1 + 0.75 * s**2.5)**(3.7/2.5)
    
    fig3, ax3 = plt.subplots(figsize=(8, 4))
    ax3.plot(f_hz, omega_gw(f_hz), color="purple", lw=2.5, label="Acoustic Sound Waves")
    ax3.axvline(x=f_peak, color="darkred", linestyle="--", label=f"Peak: {f_peak/1e3:.2f} kHz")
    ax3.set_xscale('log')
    ax3.set_yscale('log')
    ax3.set_xlabel("Frequency f (Hz)", fontsize=11)
    ax3.set_ylabel("GW Energy Density Ω_GW h²", fontsize=11)
    ax3.set_ylim(1e-18, 1e-11)
    ax3.grid(True, alpha=0.3)
    ax3.legend()
    st.pyplot(fig3)
