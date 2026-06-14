import configparser

config_reader = configparser.ConfigParser()
config_reader.read('config/config.ini')

class ConfigReader():
    @staticmethod
    def get_url():
        return config_reader['DEFAULT']['base_url']

    @staticmethod
    def get_browser():
        return config_reader['DEFAULT']['browser']

    @staticmethod
    def get_timeout():
        return config_reader['DEFAULT']['timeout']