from chain_of_responsibility import BotSupport, EngineerSupport, OperatorSupport
from iterator import TaskItem, TaskList
from strategy import CardPayment, CryptoPayment, SBPPayment, ShoppingCart


def main() -> None:
    print('[Strategy]')
    cart = ShoppingCart()
    cart.set_payment_strategy(CardPayment())
    cart.checkout(2500)
    cart.set_payment_strategy(SBPPayment())
    cart.checkout(990)
    cart.set_payment_strategy(CryptoPayment())
    cart.checkout(15000)

    print('\n[Chain of Responsibility]')
    bot = BotSupport()
    operator = OperatorSupport()
    engineer = EngineerSupport()
    bot.set_next(operator).set_next(engineer)

    bot.handle(1, 'Где посмотреть статус заказа?')
    bot.handle(2, 'Нужно изменить адрес доставки')
    bot.handle(3, 'Сервис авторизации не отвечает')
    bot.handle(5, 'Неизвестная ошибка')

    print('\n[Iterator]')
    tasks = TaskList()
    tasks.add_task(TaskItem('Сдать лабу 4', 1))
    tasks.add_task(TaskItem('Поправить тесты', 2))
    tasks.add_task(TaskItem('Залить в git', 3))

    for item in tasks:
        print('Задача:', item)


if __name__ == '__main__':
    main()
