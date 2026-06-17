"""Mantenha a tela ativa até um horário limite.

Script responsável por manter a tela do Windows ativa até um horário
configurado. Ao atingir o horário limite, restaura a configuração padrão
de energia e bloqueia a estação de trabalho.

Developed by: João Netto
Updated by: João Netto
"""

import ctypes
import time
from datetime import datetime, time as datetime_time, timedelta

# Flags de estado de execução do Windows.
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002

# Configurações principais.
"""
Exemplo de horários limite:

HORARIO_LIMITE = datetime_time(5, 0)    # 05:00
HORARIO_LIMITE = datetime_time(23, 0)   # 23:00
HORARIO_LIMITE = datetime_time(20, 30)  # 20:30
HORARIO_LIMITE = datetime_time(0, 0)    # 00:00

"""
HORARIO_LIMITE = datetime_time(
    5, 0
)  # Horário limite para manter a tela ativa (5:00 AM).
INTERVALO_VERIFICACAO_SEGUNDOS = 30  # Intervalo de verificação em segundos.


def manter_tela_ativa() -> None:
    """Mantenha o sistema e a tela ativos."""
    ctypes.windll.kernel32.SetThreadExecutionState(
        ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
    )


def restaurar_configuracao_padrao() -> None:
    """Restaure o estado padrão de energia do sistema."""
    ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)


def bloquear_estacao() -> None:
    """Bloqueie a estação de trabalho do Windows."""
    ctypes.windll.user32.LockWorkStation()


def obter_proximo_horario_limite() -> datetime:
    """Retorne a próxima data e hora limite para encerramento."""
    agora = datetime.now()
    horario_limite = datetime.combine(agora.date(), HORARIO_LIMITE)

    if agora >= horario_limite:
        horario_limite += timedelta(days=1)

    return horario_limite


def aguardar_ate_limite_e_bloquear(horario_limite: datetime) -> None:
    """Mantenha a tela ativa até o horário limite e bloqueie o Windows."""
    while True:
        agora = datetime.now()

        if agora >= horario_limite:
            print("Horário limite atingido. Bloqueando a tela...")
            time.sleep(1)
            bloquear_estacao()
            break

        manter_tela_ativa()
        time.sleep(INTERVALO_VERIFICACAO_SEGUNDOS)


def main() -> None:
    """Execute a rotina principal de manutenção da tela ativa."""
    horario_limite = obter_proximo_horario_limite()

    print(f"Mantendo a tela ativa até {horario_limite.strftime('%d/%m/%Y %H:%M')}.")
    print("Quando chegar no horário limite, o script vai parar e bloquear a tela.")
    print("Pressione CTRL + C para parar antes.")

    try:
        aguardar_ate_limite_e_bloquear(horario_limite)

    except KeyboardInterrupt:
        print("Finalizado manualmente.")

    finally:
        restaurar_configuracao_padrao()
        print("Configuração normal restaurada.")


if __name__ == "__main__":
    main()
