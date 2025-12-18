import os
import sys
import subprocess

def install_requirements():
    """Instala os pacotes listados no requirements.txt."""
    requirements_file = "requirements.txt"

    # Verifica se o arquivo existe
    if not os.path.exists(requirements_file):
        print(f"❌ Arquivo '{requirements_file}' não encontrado.")
        sys.exit(1)

    python_exec = sys.executable

    print("📦 Instalando dependências do requirements.txt...\n")

    try:
        # Atualiza o pip
        subprocess.check_call([python_exec, "-m", "pip", "install", "--upgrade", "pip"])

        # Instala sem cache
        subprocess.check_call([
            python_exec, "-m", "pip", "install",
            "--no-cache-dir",
            "-r", requirements_file
        ])

        print("\n✅ Instalação concluída com sucesso!")

    except subprocess.CalledProcessError as e:
        print(f"\n❌ Ocorreu um erro durante a instalação: {e}")
        sys.exit(1)


if __name__ == "__main__":
    install_requirements()