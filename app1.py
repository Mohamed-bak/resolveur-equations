import streamlit as st
from Fonctions import equation_second_degre_simple

st.title("📐 Résolution des Équations Mathématiques")

# Équations de second degré
st.subheader("Équations de second degré")

with st.expander("*Rappel Mathématique*", expanded=False):
    st.markdown("""
        Soient *a*, *b* et *c* des nombres réels. Pour une équation du second degré de la forme :
        """)
    st.latex(r"ax^2 + bx + c = 0")
        
    st.markdown("Les solutions sont données par :")
    st.latex(r"x = \frac{-b \pm \sqrt{\Delta}}{2a}")
        
    st.markdown("Où le discriminant est :")
    st.latex(r"\Delta = b^2 - 4ac")
        
    st.markdown("""
        **Cas particuliers :**
        - Δ > 0 : Deux solutions réelles distinctes
        - Δ = 0 : Une solution réelle double  
        - Δ < 0 : Deux solutions complexes conjuguées
        """)

col1, col2 = st.columns(2)

with col1:
    a = st.number_input("Coefficient a", value=1.0, step=0.1)
    b = st.number_input("Coefficient b", value=2.0, step=0.1)
    c = st.number_input("Coefficient c", value=1.0, step=0.1)

with col2:
    if st.button("Calculer les solutions", type="primary"):
        solutions = equation_second_degre_simple(a, b, c)
        
        # Affichage de l'équation
        st.markdown("**Équation :**")
        st.latex(f"{a}x² + {b}x + {c} = 0")
        
        # Affichage des solutions selon le type
        st.markdown("**Solutions :**")
        
        if isinstance(solutions, tuple):
            if len(solutions) == 2:
                x1, x2 = solutions
                if isinstance(x1, complex):
                    # Solutions complexes
                    st.latex(f"x_1 = {x1.real:.4f} {x1.imag:+.4f}i")
                    st.latex(f"x_2 = {x2.real:.4f} {x2.imag:+.4f}i")
                    st.info("Deux solutions complexes conjuguées")
                else:
                    # Deux solutions réelles
                    st.latex(f"x_1 = {x1:.4f}")
                    st.latex(f"x_2 = {x2:.4f}")
                    st.success("Deux solutions réelles distinctes")
            else:
                # Solution double
                st.latex(f"x = {solutions[0]:.4f}")
                st.warning("Une solution réelle double")
        
        elif isinstance(solutions, str):
            # Cas particuliers (équation du premier degré, etc.)
            st.info(solutions)
        
        else:
            # Autres cas
            st.latex(f"x = {solutions:.4f}")

