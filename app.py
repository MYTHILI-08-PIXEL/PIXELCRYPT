import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import io
import time
from PIL import Image
from math import gcd


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="PIXELCRYPT | Image Security System",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. MATRIX CONFIGURATION
# =========================================================

DEFAULT_KEY = np.array([
    [3, 3],
    [2, 5]
], dtype=np.int64)

MODULUS = 256


# =========================================================
# 3. ORIGINAL DARK NEON CYBERPUNK THEME
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700;800;900&family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --background: #090B18;
    --sidebar: #111326;
    --card: #1D2040;
    --purple: #A855F7;
    --cyan: #00E5FF;
    --pink: #F472B6;
    --green: #00D6A0;
    --white: #FFFFFF;
    --text: #E4E4F7;
    --muted: #B8B5D3;
}

.stApp {
    background:
        radial-gradient(circle at 10% 10%, #211442 0%, transparent 30%),
        radial-gradient(circle at 90% 20%, #102B45 0%, transparent 30%),
        linear-gradient(135deg, #090B18, #11152B, #17132C);

    color: var(--white);
    font-family: 'Inter', sans-serif;
}

.block-container {
    padding-top: 4.5rem !important;
    padding-bottom: 3rem !important;
}

header[data-testid="stHeader"] {
    background: rgba(9, 11, 24, 0.98) !important;
    border-bottom: 1px solid #34365C;
}

header[data-testid="stHeader"] button {
    color: #00E5FF !important;
}

h1, h2, h3, h4 {
    font-family: 'Orbitron', sans-serif !important;
    color: #FFFFFF !important;
    font-weight: 800 !important;
    letter-spacing: 0.5px;
}

h1 {
    font-size: 46px !important;
}

h2 {
    font-size: 32px !important;
}

h3 {
    font-size: 24px !important;
}

.stApp p,
.stApp label,
.stMarkdown p,
.stMarkdown li {
    color: #E0DDF3 !important;
    font-size: 16px;
    line-height: 1.75;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #111326 0%,
        #19142F 55%,
        #101D32 100%
    ) !important;

    border-right: 1px solid #45416F;
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 2rem !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 23px !important;
    font-weight: 900 !important;
}

/* SIDEBAR NAVIGATION */

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 10px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: linear-gradient(
        110deg,
        #20213D,
        #25213E
    ) !important;

    border: 1px solid #39365F !important;
    border-radius: 14px !important;
    padding: 12px 14px !important;
    min-height: 52px;

    transition: all 0.3s ease !important;

    box-shadow: 0 4px 12px rgba(0,0,0,0.25);
}

section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #F0EDFF !important;
    font-size: 16px !important;
    font-weight: 800 !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: linear-gradient(
        110deg,
        #542B83,
        #174F72
    ) !important;

    border-color: #00E5FF !important;
    transform: translateX(6px);

    box-shadow: 0 0 18px rgba(0,229,255,0.3);
}

section[data-testid="stSidebar"] hr {
    border-color: #514A79;
    margin: 25px 0;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #1D2040,
        #292044
    );

    border: 1px solid #51447B;
    border-radius: 18px;
    padding: 20px;

    box-shadow: 0 8px 22px rgba(0,0,0,0.3);

    transition: 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: #00E5FF;
    transform: translateY(-4px);
    box-shadow: 0 0 20px rgba(0,229,255,0.15);
}

div[data-testid="stMetric"] label {
    color: #C3BCE7 !important;
    font-size: 15px !important;
    font-weight: 800 !important;
}

div[data-testid="stMetricValue"] {
    color: #00E5FF !important;
    font-size: 34px !important;
    font-weight: 900 !important;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        120deg,
        #8B35E8,
        #00AFCB
    ) !important;

    color: #FFFFFF !important;
    border: none !important;
    border-radius: 13px !important;

    padding: 12px 22px !important;

    font-size: 16px !important;
    font-weight: 900 !important;

    transition: all 0.3s ease !important;

    box-shadow: 0 5px 18px rgba(0,229,255,0.2);
}

.stButton > button:hover {
    background: linear-gradient(
        120deg,
        #B04DFF,
        #00E5FF
    ) !important;

    transform: translateY(-3px);

    box-shadow: 0 0 25px rgba(0,229,255,0.4);
}

/* INPUT FIELDS */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #20213D !important;
    color: #FFFFFF !important;
    border: 1px solid #555080 !important;
    border-radius: 10px !important;
    font-size: 16px !important;
}

.stSelectbox div[data-baseweb="select"] {
    background: #20213D !important;
    color: white !important;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: #1B1D38 !important;
    border: 1px dashed #00D9F5 !important;
    border-radius: 16px !important;
    padding: 16px !important;
}

/* TABS */

.stTabs [data-baseweb="tab"] {
    color: #DCD9F1 !important;
    font-size: 16px !important;
    font-weight: 800 !important;
}

.stTabs [aria-selected="true"] {
    color: #00E5FF !important;
    border-bottom: 3px solid #00E5FF !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: #1D2040;
    border: 1px solid #51447B;
    border-radius: 14px;
}

/* ALERTS */

[data-testid="stAlert"] {
    background: #20213D;
    border-radius: 12px;
}

/* DATAFRAME */

[data-testid="stDataFrame"] {
    border: 1px solid #51447B;
    border-radius: 12px;
}

/* CAPTIONS */

[data-testid="stCaptionContainer"] {
    color: #B8B5D3 !important;
    font-size: 14px !important;
}

/* CUSTOM TITLE */

.pixel-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 48px;
    font-weight: 900;
    color: white;

    text-shadow:
        0 0 8px #A855F7,
        0 0 20px #7C3AED,
        0 0 35px rgba(0,229,255,0.4);
}

.pixel-subtitle {
    color: #BFC8E8;
    font-size: 18px;
    font-weight: 600;
}

.neon-label {
    display: inline-block;
    padding: 7px 15px;
    border-radius: 30px;

    background: rgba(168,85,247,0.15);
    border: 1px solid #A855F7;

    color: #D9B8FF;
    font-size: 12px;
    font-weight: 900;
    letter-spacing: 2px;
}

/* GLASS CARDS */

.custom-card {
    background: linear-gradient(
        135deg,
        rgba(37,39,71,0.95),
        rgba(25,28,55,0.95)
    );

    border: 1px solid #51447B;
    border-radius: 18px;

    padding: 24px;

    box-shadow: 0 8px 25px rgba(0,0,0,0.25);

    transition: all 0.3s ease;
}

.custom-card:hover {
    border-color: #00E5FF;
    box-shadow: 0 0 22px rgba(0,229,255,0.15);
    transform: translateY(-3px);
}

.custom-card h3 {
    color: #FFFFFF;
    font-size: 22px;
}

.custom-card p {
    color: #D0CDE8;
    font-size: 16px;
}

.neon-text {
    color: #00E5FF;
    font-weight: 900;
}

/* SCROLLBAR */

::-webkit-scrollbar {
    width: 9px;
}

::-webkit-scrollbar-track {
    background: #101225;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(#9B45FF, #00D9E8);
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 4. MATHEMATICAL FUNCTIONS
# =========================================================

def get_determinant(matrix):
    """
    Exact determinant calculation for a 2x2 matrix.
    """

    return int(
        matrix[0, 0] * matrix[1, 1]
        - matrix[0, 1] * matrix[1, 0]
    )


def get_cofactor(matrix):

    a = int(matrix[0, 0])
    b = int(matrix[0, 1])
    c = int(matrix[1, 0])
    d = int(matrix[1, 1])

    return np.array([
        [d, -c],
        [-b, a]
    ], dtype=np.int64)


def get_adjoint(matrix):

    return get_cofactor(matrix).T


def extended_gcd(a, b):

    if b == 0:
        return a, 1, 0

    g, x1, y1 = extended_gcd(b, a % b)

    return g, y1, x1 - (a // b) * y1


def modular_inverse(matrix, modulus=256):

    determinant = get_determinant(matrix) % modulus

    if gcd(determinant, modulus) != 1:

        raise ValueError(
            "Modular inverse does not exist."
        )

    _, inverse_det, _ = extended_gcd(
        determinant,
        modulus
    )

    inverse_det %= modulus

    inverse_matrix = (
        inverse_det * get_adjoint(matrix)
    ) % modulus

    return inverse_matrix.astype(np.int64)


def validate_matrix(matrix):

    determinant = get_determinant(matrix)

    determinant_mod = determinant % MODULUS

    return gcd(determinant_mod, MODULUS) == 1


def generate_valid_matrix():
    """Generate a random 2x2 matrix whose determinant is invertible mod 256."""
    while True:
        candidate = np.random.randint(0, MODULUS, size=(2, 2), dtype=np.int64)
        determinant_mod = get_determinant(candidate) % MODULUS
        if gcd(determinant_mod, MODULUS) == 1:
            return candidate


def generate_matrix_callback():
    """Populate the Dashboard matrix inputs with a newly generated valid key."""
    generated = generate_valid_matrix()
    st.session_state.matrix_11 = int(generated[0, 0])
    st.session_state.matrix_12 = int(generated[0, 1])
    st.session_state.matrix_21 = int(generated[1, 0])
    st.session_state.matrix_22 = int(generated[1, 1])


# =========================================================
# 5. IMAGE PROCESSING FUNCTIONS
# =========================================================

def prepare_image(uploaded_file):

    return Image.open(uploaded_file).convert("RGB")


def encrypt_image(image, key):

    original_array = np.array(image, dtype=np.uint8)

    height, width, channels = original_array.shape

    encrypted_channels = []

    for channel in range(channels):

        pixels = original_array[:, :, channel].flatten()

        if len(pixels) % 2 != 0:
            pixels = np.append(pixels, 0)

        pixel_pairs = pixels.reshape(-1, 2)

        encrypted_pairs = (
            pixel_pairs.astype(np.int64) @ key.T
        ) % MODULUS

        encrypted_channels.append(
            encrypted_pairs.flatten().astype(np.uint8)
        )

    encrypted_array = np.zeros_like(original_array)

    for channel in range(channels):

        encrypted_array[:, :, channel] = (
            encrypted_channels[channel][:height * width]
            .reshape(height, width)
        )

    return (
        Image.fromarray(encrypted_array),
        encrypted_channels,
        original_array.shape
    )


def decrypt_image(
    encrypted_channels,
    original_shape,
    key_inverse
):

    height, width, channels = original_shape

    decrypted_array = np.zeros(
        original_shape,
        dtype=np.uint8
    )

    for channel in range(channels):

        encrypted_pixels = encrypted_channels[channel]

        encrypted_pairs = encrypted_pixels.reshape(-1, 2)

        decrypted_pairs = (
            encrypted_pairs.astype(np.int64) @ key_inverse.T
        ) % MODULUS

        decrypted_pixels = decrypted_pairs.flatten()

        decrypted_array[:, :, channel] = (
            decrypted_pixels[:height * width]
            .reshape(height, width)
            .astype(np.uint8)
        )

    return Image.fromarray(decrypted_array)


def image_to_bytes(image):

    buffer = io.BytesIO()

    image.save(buffer, format="PNG")

    return buffer.getvalue()


# =========================================================
# 6. SESSION STATE INITIALIZATION
# =========================================================

defaults = {
    "original_image": None,
    "encrypted_image": None,
    "encrypted_channels": None,
    "original_shape": None,
    "decrypted_image": None,
    "verification": None,
    "encryption_time": None,

    "active_key": DEFAULT_KEY.copy(),
    "active_inverse": modular_inverse(DEFAULT_KEY),

    "matrix_11": 3,
    "matrix_12": 3,
    "matrix_21": 2,
    "matrix_22": 5,

    "nav_page": "🏠 Dashboard"
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# 7. NAVIGATION CALLBACK
# =========================================================

def navigate_to(page):

    st.session_state.nav_page = page


# =========================================================
# 8. SIDEBAR NAVIGATION
# =========================================================

pages = [
    "🏠 Dashboard",
    "🔐 Encryption Studio",
    "🔓 Decryption Studio",
    "📐 Matrix Laboratory",
    "🧩 Pixel Explorer",
    "📊 Results & Analysis",
    "ℹ️ About Project"
]

with st.sidebar:

    st.markdown(
        '<div class="pixel-title" style="font-size:29px;">PIXELCRYPT</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p style="color:#00E5FF;font-weight:800;letter-spacing:2px;">MATRIX SECURITY SYSTEM</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("## NAVIGATION")

    st.radio(
        "Navigate",
        pages,
        key="nav_page",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("## SYSTEM STATUS")

    st.success("SYSTEM ONLINE")

    st.html("""
    <div style="
        background:#20213D;
        padding:15px;
        border-radius:12px;
        border:1px solid #00D6A0;
    ">
        <p style="color:#00D6A0;font-weight:900;">
            ● ENCRYPTION ENGINE ACTIVE
        </p>

        <p style="color:#E0DDF3;">
            Matrix: 2 × 2<br>
            Modulus: 256<br>
            Key: Valid
        </p>
    </div>
    """)

    st.markdown("---")

    st.caption("PIXELCRYPT © 2026")
    st.caption("Matrix-Based Image Security")


selected_page = st.session_state.nav_page


# =========================================================
# 9. MAIN HEADER
# =========================================================

st.markdown(
    '<span class="neon-label">MATRIX-BASED IMAGE SECURITY</span>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="pixel-title">PIXELCRYPT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="pixel-subtitle">Transforming images through the power of matrices.</div>',
    unsafe_allow_html=True
)

st.write("")


# =========================================================
# 10. DASHBOARD
# =========================================================

if selected_page == "🏠 Dashboard":

    st.header("Dashboard")

    st.write(
        "Welcome to PIXELCRYPT — your interactive matrix-based "
        "image encryption and decryption laboratory."
    )

    active_key = st.session_state.active_key

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("MATRIX SIZE", "2 × 2")

    with col2:
        st.metric("MODULUS", "256")

    with col3:
        st.metric(
            "DETERMINANT",
            get_determinant(active_key)
        )

    with col4:
        st.metric("SYSTEM", "ACTIVE")

    st.write("")
    st.divider()

    # -----------------------------------------------------
    # DYNAMIC MATRIX CONTROLLER
    # -----------------------------------------------------

    st.header("🔑 Dynamic Encryption Matrix")

    st.write(
        "Change the four matrix values here. "
        "The selected matrix will be used in Encryption Studio "
        "and Decryption Studio after applying it."
    )

    matrix_col1, matrix_col2 = st.columns(2)

    with matrix_col1:

        matrix_11 = st.number_input(
            "K₁₁",
            min_value=-10000,
            max_value=10000,
            step=1,
            key="matrix_11"
        )

        matrix_21 = st.number_input(
            "K₂₁",
            min_value=-10000,
            max_value=10000,
            step=1,
            key="matrix_21"
        )

    with matrix_col2:

        matrix_12 = st.number_input(
            "K₁₂",
            min_value=-10000,
            max_value=10000,
            step=1,
            key="matrix_12"
        )

        matrix_22 = st.number_input(
            "K₂₂",
            min_value=-10000,
            max_value=10000,
            step=1,
            key="matrix_22"
        )

    st.markdown("#### Automatic Key Generator")
    st.write(
        "Generate a random 2 × 2 matrix that has a modular inverse "
        "under modulus 256. The generated values will appear in the "
        "matrix inputs above; click APPLY MATRIX KEY to activate them."
    )
    st.button(
        "🎲 GENERATE VALID MATRIX",
        use_container_width=True,
        on_click=generate_matrix_callback,
        key="generate_valid_matrix_button"
    )

    candidate_key = np.array([
        [matrix_11, matrix_12],
        [matrix_21, matrix_22]
    ], dtype=np.int64)

    candidate_det = get_determinant(candidate_key)

    candidate_gcd = gcd(
        candidate_det % MODULUS,
        MODULUS
    )

    candidate_valid = candidate_gcd == 1

    st.markdown("#### Matrix Preview")

    st.latex(
        rf"K = \begin{{bmatrix}}"
        rf"{matrix_11} & {matrix_12}\\"
        rf"{matrix_21} & {matrix_22}"
        rf"\end{{bmatrix}}"
    )

    metric_col1, metric_col2, metric_col3 = st.columns(3)

    metric_col1.metric(
        "DETERMINANT",
        candidate_det
    )

    metric_col2.metric(
        "GCD WITH 256",
        candidate_gcd
    )

    metric_col3.metric(
        "MATRIX STATUS",
        "VALID" if candidate_valid else "INVALID"
    )

    if candidate_valid:

        candidate_inverse = modular_inverse(candidate_key)

        st.success(
            "Valid matrix. A modular inverse exists modulo 256."
        )

        st.markdown("**Modular Inverse**")

        st.latex(
            rf"K^{{-1}} = \begin{{bmatrix}}"
            rf"{candidate_inverse[0,0]} & {candidate_inverse[0,1]}\\"
            rf"{candidate_inverse[1,0]} & {candidate_inverse[1,1]}"
            rf"\end{{bmatrix}}"
        )

    else:

        candidate_inverse = None

        st.error(
            f"Invalid matrix: gcd({candidate_det % MODULUS}, 256) "
            f"= {candidate_gcd}. Change the values to make the GCD equal to 1."
        )

    if st.button(
        "⚡ APPLY MATRIX KEY",
        use_container_width=True,
        disabled=not candidate_valid,
        key="apply_dashboard_matrix"
    ):

        st.session_state.active_key = candidate_key.copy()

        st.session_state.active_inverse = candidate_inverse.copy()

        # Clear previous encryption results.

        st.session_state.encrypted_image = None
        st.session_state.encrypted_channels = None
        st.session_state.original_shape = None
        st.session_state.decrypted_image = None
        st.session_state.verification = None
        st.session_state.encryption_time = None

        st.success(
            "New matrix key applied successfully. "
            "Previous encryption results were cleared."
        )

        st.rerun()

    st.caption(
        "The active matrix changes only when you click APPLY MATRIX KEY."
    )

    st.write("")
    st.divider()

    # -----------------------------------------------------
    # WORKSPACE CARDS
    # -----------------------------------------------------

    st.header("Explore Your Workspace")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="custom-card">
            <h3>🔐 Encryption Studio</h3>
            <p>Transform image pixels using modular matrix multiplication.</p>
            <p class="neon-text">C = PKᵀ (mod 256)</p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Open Encryption Studio",
            use_container_width=True,
            on_click=navigate_to,
            args=("🔐 Encryption Studio",)
        )

    with col2:

        st.markdown("""
        <div class="custom-card">
            <h3>🔓 Decryption Studio</h3>
            <p>Recover the original image using the modular inverse.</p>
            <p class="neon-text">P = CK⁻¹ᵀ (mod 256)</p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Open Decryption Studio",
            use_container_width=True,
            on_click=navigate_to,
            args=("🔓 Decryption Studio",)
        )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="custom-card">
            <h3>📐 Matrix Laboratory</h3>
            <p>Explore determinants, cofactors, adjoints and modular inverses.</p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Open Matrix Laboratory",
            use_container_width=True,
            on_click=navigate_to,
            args=("📐 Matrix Laboratory",)
        )

    with col2:

        st.markdown("""
        <div class="custom-card">
            <h3>📊 Results & Analysis</h3>
            <p>Study image statistics, pixel distributions and recovery accuracy.</p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Open Results & Analysis",
            use_container_width=True,
            on_click=navigate_to,
            args=("📊 Results & Analysis",)
        )

    st.info(
        "Select a workspace from the left navigation panel to begin."
    )


# =========================================================
# 11. ENCRYPTION STUDIO
# =========================================================

elif selected_page == "🔐 Encryption Studio":

    st.header("🔐 Encryption Studio")

    st.write(
        "Upload an image and transform its pixel values "
        "using matrix multiplication modulo 256."
    )

    active_key = st.session_state.active_key

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["png", "jpg", "jpeg"],
        key="encrypt_upload"
    )

    if uploaded_file:

        try:

            image = prepare_image(uploaded_file)

            current_array = np.array(image)

            if (
                st.session_state.original_image is None
                or not np.array_equal(
                    current_array,
                    st.session_state.original_image
                )
            ):

                st.session_state.original_image = current_array
                st.session_state.encrypted_image = None
                st.session_state.encrypted_channels = None
                st.session_state.original_shape = None
                st.session_state.decrypted_image = None
                st.session_state.verification = None
                st.session_state.encryption_time = None

        except Exception as error:

            st.error(f"Unable to load image: {error}")
            st.stop()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Original Image")

            st.image(
                image,
                use_container_width=True
            )

        with col2:

            st.subheader("Image Information")

            st.metric("Width", image.width)
            st.metric("Height", image.height)

            st.write("Image format: RGB")
            st.write("Pixel channels: 3")

        st.divider()

        st.subheader("Active Encryption Matrix")

        st.dataframe(
            active_key,
            use_container_width=True
        )

        st.write(
            "Determinant:",
            get_determinant(active_key)
        )

        st.write("Modulus:", MODULUS)

        if st.button(
            "🔐 ENCRYPT IMAGE",
            use_container_width=True
        ):

            start_time = time.time()

            (
                encrypted_image,
                encrypted_channels,
                original_shape
            ) = encrypt_image(image, active_key)

            end_time = time.time()

            st.session_state.encrypted_image = encrypted_image
            st.session_state.encrypted_channels = encrypted_channels
            st.session_state.original_shape = original_shape
            st.session_state.encryption_time = end_time - start_time

            st.session_state.decrypted_image = None
            st.session_state.verification = None

            st.success("Image encrypted successfully!")

            st.rerun()

    if st.session_state.encrypted_image is not None:

        st.divider()

        st.subheader("Encrypted Image")

        st.image(
            st.session_state.encrypted_image,
            use_container_width=True
        )

        st.success("Encryption completed successfully.")

        st.metric(
            "Encryption Time",
            f"{st.session_state.encryption_time:.5f} seconds"
        )

        st.download_button(
            "⬇️ Download Encrypted Image",
            data=image_to_bytes(
                st.session_state.encrypted_image
            ),
            file_name="pixelcrypt_encrypted.png",
            mime="image/png",
            use_container_width=True
        )

        st.warning(
            "The downloaded PNG is an encrypted preview. "
            "It does not contain all metadata and padded pixel data "
            "needed for exact decryption. Keep this app session active "
            "to decrypt the image here."
        )


# =========================================================
# 12. DECRYPTION STUDIO
# =========================================================

elif selected_page == "🔓 Decryption Studio":

    st.header("🔓 Decryption Studio")

    st.write(
        "Recover your original image using the modular inverse "
        "of the encryption matrix."
    )

    if st.session_state.encrypted_channels is None:

        st.warning(
            "No encrypted image is available. "
            "Please encrypt an image in the Encryption Studio first."
        )

    else:

        active_inverse = st.session_state.active_inverse

        st.subheader("Active Modular Inverse")

        st.dataframe(
            active_inverse,
            use_container_width=True
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Encrypted Image")

            st.image(
                st.session_state.encrypted_image,
                use_container_width=True
            )

        with col2:

            st.subheader("Decryption Process")

            st.write("Matrix size: 2 × 2")
            st.write("Modulus: 256")
            st.write("Inverse matrix: Available")

            if st.button(
                "🔓 DECRYPT IMAGE",
                use_container_width=True
            ):

                decrypted_image = decrypt_image(
                    st.session_state.encrypted_channels,
                    st.session_state.original_shape,
                    active_inverse
                )

                st.session_state.decrypted_image = decrypted_image

                original_array = st.session_state.original_image

                decrypted_array = np.array(decrypted_image)

                st.session_state.verification = np.array_equal(
                    original_array,
                    decrypted_array
                )

                st.rerun()

        if st.session_state.decrypted_image is not None:

            st.divider()

            st.subheader("Recovered Original Image")

            st.image(
                st.session_state.decrypted_image,
                use_container_width=True
            )

            if st.session_state.verification:

                st.success(
                    "VERIFIED: Original and decrypted pixels match exactly."
                )

            else:

                st.error(
                    "Verification failed. Pixel values do not match."
                )

            st.download_button(
                "⬇️ Download Decrypted Image",
                data=image_to_bytes(
                    st.session_state.decrypted_image
                ),
                file_name="pixelcrypt_decrypted.png",
                mime="image/png",
                use_container_width=True
            )


# =========================================================
# 13. MATRIX LABORATORY
# =========================================================

elif selected_page == "📐 Matrix Laboratory":

    st.header("📐 Matrix Laboratory")

    st.write(
        "Explore the mathematical concepts used in PIXELCRYPT."
    )

    active_key = st.session_state.active_key
    active_inverse = st.session_state.active_inverse

    tab1, tab2, tab3, tab4 = st.tabs([
        "Determinant",
        "Cofactor & Adjoint",
        "Modular Inverse",
        "Verification"
    ])

    with tab1:

        st.subheader("Determinant Calculation")

        st.latex(
            rf"K = \begin{{bmatrix}}"
            rf"{active_key[0,0]} & {active_key[0,1]}\\"
            rf"{active_key[1,0]} & {active_key[1,1]}"
            rf"\end{{bmatrix}}"
        )

        st.latex(
            rf"|K| = ({active_key[0,0]} \times {active_key[1,1]})"
            rf" - ({active_key[0,1]} \times {active_key[1,0]})"
        )

        st.latex(
            rf"|K| = {get_determinant(active_key)}"
        )

        st.metric(
            "Determinant",
            get_determinant(active_key)
        )

        determinant_gcd = gcd(
            get_determinant(active_key) % MODULUS,
            MODULUS
        )

        st.write(
            f"gcd({get_determinant(active_key) % MODULUS}, 256) "
            f"= {determinant_gcd}"
        )

        if determinant_gcd == 1:

            st.success(
                "The active matrix has a modular inverse modulo 256."
            )

        else:

            st.error(
                "The active matrix does not have a modular inverse modulo 256."
            )

    with tab2:

        st.subheader("Cofactor Matrix")

        st.write("Original Matrix")

        st.dataframe(
            active_key,
            use_container_width=True
        )

        st.write("Cofactor Matrix")

        st.dataframe(
            get_cofactor(active_key),
            use_container_width=True
        )

        st.write("Adjoint Matrix")

        st.dataframe(
            get_adjoint(active_key),
            use_container_width=True
        )

    with tab3:

        st.subheader("Modular Inverse")

        st.write("Encryption Matrix")

        st.dataframe(
            active_key,
            use_container_width=True
        )

        st.write("Modular Inverse Matrix")

        st.dataframe(
            active_inverse,
            use_container_width=True
        )

        st.write(
            "The modular inverse is calculated using the "
            "determinant inverse and adjoint matrix."
        )

    with tab4:

        st.subheader("Identity Verification")

        identity = (
            active_key @ active_inverse
        ) % MODULUS

        st.write("Matrix multiplication:")

        st.dataframe(
            identity,
            use_container_width=True
        )

        expected_identity = np.eye(2, dtype=np.int64)

        if np.array_equal(identity, expected_identity):

            st.success(
                "Verified! K × K⁻¹ = I (mod 256)"
            )

        else:

            st.error("Matrix verification failed.")


# =========================================================
# 14. PIXEL EXPLORER
# =========================================================

elif selected_page == "🧩 Pixel Explorer":

    st.header("🧩 Pixel Explorer")

    st.write(
        "Explore the RGB pixel values of your uploaded image."
    )

    if st.session_state.original_image is None:

        st.warning(
            "Please upload an image in the Encryption Studio first."
        )

    else:

        original_array = st.session_state.original_image

        height, width, channels = original_array.shape

        col1, col2 = st.columns(2)

        with col1:

            st.metric("Image Width", width)

        with col2:

            st.metric("Image Height", height)

        selected_channel = st.selectbox(
            "Select RGB Channel",
            ["Red", "Green", "Blue"]
        )

        channel_index = {
            "Red": 0,
            "Green": 1,
            "Blue": 2
        }[selected_channel]

        pixel_matrix = original_array[:, :, channel_index]

        st.subheader(
            f"{selected_channel} Channel Matrix"
        )

        st.dataframe(
            pixel_matrix[:20, :20],
            use_container_width=True
        )

        st.caption(
            "Showing up to the first 20 rows and 20 columns."
        )

        st.subheader("Pixel Statistics")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Minimum",
                int(np.min(pixel_matrix))
            )

        with col2:

            st.metric(
                "Maximum",
                int(np.max(pixel_matrix))
            )

        with col3:

            st.metric(
                "Average",
                round(float(np.mean(pixel_matrix)), 2)
            )


# =========================================================
# 15. RESULTS & ANALYSIS
# =========================================================

elif selected_page == "📊 Results & Analysis":

    st.header("📊 Results & Analysis")

    st.write(
        "Analyze encryption performance and image pixel distribution."
    )

    if st.session_state.original_image is None:

        st.warning(
            "Please upload an image in the Encryption Studio first."
        )

    else:

        original = st.session_state.original_image

        st.subheader("Original Image Statistics")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Total Pixels",
                original.shape[0] * original.shape[1]
            )

        with col2:

            st.metric(
                "Image Height",
                original.shape[0]
            )

        with col3:

            st.metric(
                "Image Width",
                original.shape[1]
            )

        st.divider()

        st.subheader("RGB Pixel Distribution")

        fig, ax = plt.subplots(figsize=(10, 4))

        fig.patch.set_facecolor("#1D2040")
        ax.set_facecolor("#252747")

        colors = ["red", "lime", "cyan"]

        for index, channel in enumerate(
            ["Red", "Green", "Blue"]
        ):

            ax.hist(
                original[:, :, index].flatten(),
                bins=30,
                alpha=0.45,
                color=colors[index],
                label=channel
            )

        ax.set_title(
            "RGB Pixel Distribution",
            color="white"
        )

        ax.set_xlabel(
            "Pixel Intensity",
            color="white"
        )

        ax.set_ylabel(
            "Frequency",
            color="white"
        )

        ax.tick_params(colors="white")
        ax.legend()

        st.pyplot(fig)

        plt.close(fig)

        st.divider()

        st.subheader("Encryption Performance")

        if st.session_state.encryption_time is not None:

            st.metric(
                "Encryption Time",
                f"{st.session_state.encryption_time:.5f} seconds"
            )

        if st.session_state.verification is not None:

            if st.session_state.verification:

                st.success(
                    "Original and decrypted pixel values match exactly."
                )

            else:

                st.error(
                    "Pixel recovery verification failed."
                )

        else:

            st.info(
                "Complete decryption to view the pixel recovery result."
            )


# =========================================================
# 16. ABOUT PROJECT
# =========================================================

elif selected_page == "ℹ️ About Project":

    st.header("ℹ️ About PIXELCRYPT")

    st.html("""
    <div class="custom-card">

        <h3>🔐 PIXELCRYPT</h3>

        <p>
        PIXELCRYPT is a mathematical image encryption and
        decryption system based on matrices, determinants
        and modular inverses.
        </p>

        <p>
        It converts image pixel values into numerical matrices
        and applies matrix multiplication modulo 256 to
        transform the pixel values.
        </p>

    </div>
    """)

    st.write("")

    st.subheader("Project Objectives")

    objectives = [
        "Understand matrix multiplication through image processing.",
        "Apply determinants to check matrix invertibility.",
        "Calculate the adjoint and modular inverse of a matrix.",
        "Encrypt image pixels using modular arithmetic.",
        "Decrypt the encrypted image using the modular inverse.",
        "Verify the recovery of original pixel values."
    ]

    for objective in objectives:

        st.markdown(f"- {objective}")

    st.divider()

    st.subheader("Technology Stack")

    col1, col2 = st.columns(2)

    with col1:

        st.html("""
        <div class="custom-card">
            <h3>Python</h3>
            <p>Core programming language</p>

            <h3>NumPy</h3>
            <p>Matrix calculations</p>

            <h3>Pillow</h3>
            <p>Image processing</p>
        </div>
        """)

    with col2:

        st.html("""
        <div class="custom-card">
            <h3>Streamlit</h3>
            <p>Interactive web application</p>

            <h3>Matplotlib</h3>
            <p>Data visualization</p>

            <h3>Modular Arithmetic</h3>
            <p>Encryption and decryption mathematics</p>
        </div>
        """)

    st.divider()

    st.subheader("Important Mathematical Note")

    st.warning(
        "PIXELCRYPT is an educational demonstration of "
        "matrix-based image transformation. It is not a "
        "replacement for modern secure encryption algorithms."
    )


# =========================================================
# 17. FOOTER
# =========================================================

st.divider()

st.html("""
<div style="
    text-align: center;
    padding: 30px 20px;
    margin-top: 25px;
    background: linear-gradient(135deg, #19142F, #20213D);
    border: 1px solid #51447B;
    border-radius: 18px;
    box-shadow: 0 0 20px rgba(0,229,255,0.10);
">

    <div style="
        font-family: Orbitron, sans-serif;
        font-size: 27px;
        font-weight: 900;
        color: #00E5FF;
        text-shadow: 0 0 12px #00E5FF;
        letter-spacing: 3px;
    ">
        PIXELCRYPT
    </div>

    <p style="
        color: #FFFFFF;
        font-size: 16px;
        font-weight: 700;
        margin-top: 12px;
    ">
        Matrix-Based Image Encryption and Decryption System
    </p>

    <p style="
        color: #B8B5D3;
        font-size: 14px;
    ">
        Built with Python | NumPy | Streamlit | Pillow
    </p>

    <div style="
        width: 100px;
        height: 3px;
        background: linear-gradient(90deg, #A855F7, #00E5FF);
        margin: 18px auto;
        border-radius: 10px;
    "></div>

    <p style="
        color: #00E5FF;
        font-size: 13px;
        font-weight: 700;
    ">
        © 2026 PIXELCRYPT | ALL RIGHTS RESERVED
    </p>

</div>
""")