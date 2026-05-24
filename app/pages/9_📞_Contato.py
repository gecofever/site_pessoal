import os
#from dotenv import load_dotenv
import streamlit as st
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

#load_dotenv()

st.set_page_config(
    page_title="Contato | Germano Nascimento",
    page_icon="📞",
    layout="wide"
)

st.title("📞 Entre em Contato")
st.markdown("---")


# ==========================
# FUNÇÃO ENVIO EMAIL
# ==========================

def enviar_email(nome, email_remetente, assunto, mensagem):

    EMAIL_DESTINO = "nascimento.germano@gmail.com"

    # virão do .env ou secrets
    EMAIL_APP = st.secrets["EMAIL_APP"]
    EMAIL_PASSWORD = st.secrets["EMAIL_PASSWORD"]

    if not EMAIL_APP or not EMAIL_PASSWORD:
        st.error("Credenciais não configuradas.")
        st.stop()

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

        servidor = smtplib.SMTP(
            "smtp.gmail.com",
            587
        )

        servidor.starttls()

        servidor.login(
            EMAIL_APP,
            EMAIL_PASSWORD
        )

        servidor.send_message(msg)

        servidor.quit()

        return True, None

    except Exception as e:

        return False, str(e)


col1, col2 = st.columns(2)

with col1:

    st.subheader("Minhas Redes e Contatos")

    st.markdown("""
**Email:** [nascimento.germano@gmail.com](mailto:nascimento.germano@gmail.com)

**WhatsApp:** [+55 (83) 98811-7900](https://wa.me/5583988117900)

**LinkedIn:** [linkedin.com/in/germanonascimento](https://www.linkedin.com/in/germanonascimento/)

**Localização:** Campina Grande – Paraíba, Brasil
""")

    st.info(
        "Buscando oportunidades como Engenheiro de Dados, Analista de Dados ou AI Engineer."
    )


with col2:

    st.subheader("Me mande uma mensagem")

    with st.form("contact_form"):

        nome = st.text_input("Seu Nome*")

        email = st.text_input("Seu E-mail*")

        assunto = st.text_input("Assunto*")

        mensagem = st.text_area(
            "Mensagem*",
            height=150
        )

        submitted = st.form_submit_button(
            "Enviar Mensagem"
        )

        if submitted:

            if not nome or not email or not assunto or not mensagem:

                st.warning(
                    "Preencha todos os campos."
                )

            else:

                with st.spinner(
                    "Enviando..."
                ):

                    sucesso, erro = enviar_email(
                        nome,
                        email,
                        assunto,
                        mensagem
                    )

                    if sucesso:

                        st.success(
                            "Mensagem enviada com sucesso 🚀"
                        )

                    else:

                        st.error(
                            f"Erro: {erro}"
                        )
