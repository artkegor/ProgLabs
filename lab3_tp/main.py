from abstract_factory import AppScreen, DarkThemeFactory, LightThemeFactory
from builder import ConfigDirector, ProdServerBuilder, TestServerBuilder
from factory_method import CsvReportService, PdfReportService
from singleton import DatabaseConnection


def main() -> None:
    print('[Singleton]')
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    db1.connect()
    print(f'Статус db2: {db2.status}, один объект: {db1 is db2}\n')

    print('[Factory Method]')
    PdfReportService().save_report('Итоги за семестр')
    CsvReportService().save_report('Список студентов')
    print()

    print('[Abstract Factory]')
    AppScreen(LightThemeFactory()).draw()
    AppScreen(DarkThemeFactory()).draw()
    print()

    print('[Builder]')
    prod_config = ConfigDirector(ProdServerBuilder()).build()
    print('Прод:', prod_config)

    test_config = ConfigDirector(TestServerBuilder()).build()
    print('Тест:', test_config)


if __name__ == '__main__':
    main()
