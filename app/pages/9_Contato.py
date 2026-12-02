"""Contato — Germano Nascimento."""
from pathlib import Path
import sys
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

import streamlit as st

_app_dir = Path(__file__).resolve().parents[1]
if str(_app_dir) not in sys.path:
    sys.path.insert(0, str(_app_dir))

from ui.theme import (  # noqa: E402
    asset,
    footer,
    page_header,
    setup_page,
)

setup_page("Contato | Germano Nascimento")


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
page_header(
    "CONTATO",
    "Vamos falar",
    "Aberto a posições em AI Engineering, Engenharia de Dados e backend Python.",
)


# ---------------------------------------------------------------------------
# Função de envio de e-mail
# ---------------------------------------------------------------------------
def _credenciais():
    try:
        app = st.secrets["EMAIL_APP"]
        senha = st.secrets["EMAIL_PASSWORD"]
    except Exception:
        return None, None
    if not app or not senha:
        return None, None
    return app, senha


def enviar_email(nome, email_remetente, assunto, mensagem):
    EMAIL_DESTINO = "nascimento.germano@gmail.com"

    EMAIL_APP, EMAIL_PASSWORD = _credenciais()

    if not EMAIL_APP or not EMAIL_PASSWORD:
        return False, "credenciais_faltando"

    try:
        msg = MIMEMultipart()
        msg["From"] = EMAIL_APP
        msg["To"] = EMAIL_DESTINO
        msg["Subject"] = f"[Site CV] {assunto}"

        corpo = f"""
Nova mensagem enviada pelo site

Nome: {nome}

Email: {email_remetente}

Mensagem:
{mensagem}
        """

        msg.attach(MIMEText(corpo, "plain", "utf-8"))

        servidor = smtplib.SMTP("smtp.gmail.com", 587)
        servidor.starttls()
        servidor.login(EMAIL_APP, EMAIL_PASSWORD)
        servidor.send_message(msg)
        servidor.quit()

        return True, None
    except Exception:
        return False, "erro_envio"


# ---------------------------------------------------------------------------
# Layout: duas colunas
# ---------------------------------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    st.markdown("### Minhas Redes e Contatos")
    st.markdown(
        """
        - **E-mail:** [nascimento.germano@gmail.com](mailto:nascimento.germano@gmail.com)
        - **WhatsApp:** [+55 83 98811-7900](https://wa.me/5583988117900)
        - **LinkedIn:** [linkedin.com/in/germanonascimento](https://www.linkedin.com/in/germanonascimento/)
        - **Localização:** Campina Grande — PB, Brasil
        - **Disponibilidade:** Remoto ou presencial na região
        """
    )
    _cv_path = Path(asset("cv", "germano-nascimento-cv.pdf"))
    if _cv_path.is_file():
        st.download_button(
            label="Baixar CV",
            data=_cv_path.read_bytes(),
            file_name="Germano-Nascimento-CV.pdf",
            mime="application/pdf",
        )

with col2:
    st.markdown("### Me mande uma mensagem")

    # Verificar credenciais antes de mostrar o formulário
    EMAIL_APP, EMAIL_PASSWORD = _credenciais()
    if EMAIL_APP is None:
        st.error("Formulário indisponível: credenciais de envio não configuradas.")
    else:
        with st.form("contact_form"):
            nome = st.text_input("Seu Nome*")
            email = st.text_input("Seu E-mail*")
            assunto = st.text_input("Assunto*")
            mensagem = st.text_area("Mensagem*", height=150)

            submitted = st.form_submit_button("Enviar Mensagem")

            if submitted:
                if not nome or not email or not assunto or not mensagem:
                    st.warning("Preencha todos os campos.")
                elif "@" not in email:
                    st.warning("E-mail inválido.")
                else:
                    with st.spinner("Enviando..."):
                        sucesso, erro = enviar_email(nome, email, assunto, mensagem)

                    if sucesso:
                        st.success("Mensagem enviada. Respondo em até um dia útil.")
                    else:
                        st.error("Não foi possível enviar agora. Tente o e-mail direto.")


# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
footer()
