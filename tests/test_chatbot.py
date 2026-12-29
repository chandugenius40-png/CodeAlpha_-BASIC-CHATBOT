
import unittest
from src.chatbot import get_response


class TestChatbot(unittest.TestCase):

    def test_hello_message(self):
        self.assertEqual(
            get_response("hello"),
            "Hi! How can I help you?"
        )

    def test_how_are_you(self):
        self.assertEqual(
            get_response("how are you"),
            "I'm fine, thanks! How about you?"
        )

    def test_name_message(self):
        self.assertEqual(
            get_response("what is your name"),
            "I am a simple Python chatbot."
        )

    def test_bye_message(self):
        self.assertEqual(
            get_response("bye"),
            "Goodbye! Have a nice day!"
        )

    def test_unknown_message(self):
        self.assertEqual(
            get_response("open the door"),
            "Sorry, I don't understand that message."
        )


if __name__ == "__main__":
    unittest.main()
