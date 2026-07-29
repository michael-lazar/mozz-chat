from chatroom.app import MessageQueue, get_username


class FakeRequest:
    def __init__(self, environ):
        self.environ = environ


def test_get_username_with_client_cert():
    request = FakeRequest({"REMOTE_USER": "mozz", "REMOTE_ADDR": "10.0.0.1"})
    assert get_username(request) == "mozz"


def test_get_username_anonymous():
    request = FakeRequest({"REMOTE_ADDR": "10.0.0.1"})
    assert get_username(request) == "10.0.0.1"


def test_publish_appends_to_history_file(tmp_path):
    filename = str(tmp_path / "history.txt")
    queue = MessageQueue(filename)
    queue.publish("<mozz> hello")

    assert len(queue.history_log) == 1
    line = queue.history_log[0]
    assert line.endswith("<mozz> hello\n")

    with open(filename) as fp:
        assert fp.read() == line


def test_history_reloaded_from_file(tmp_path):
    filename = str(tmp_path / "history.txt")
    queue = MessageQueue(filename)
    queue.publish("<mozz> hello")
    queue.publish("<mozz> goodbye")

    queue2 = MessageQueue(filename)
    assert list(queue2.history_log) == list(queue.history_log)


def test_history_keeps_last_500_messages(tmp_path):
    queue = MessageQueue(str(tmp_path / "history.txt"))
    for n in range(550):
        queue.publish(f"<mozz> message {n}")

    assert len(queue.history_log) == 500
    assert queue.history_log[0].endswith("<mozz> message 50\n")


def test_missing_history_dir_is_created(tmp_path):
    filename = str(tmp_path / "nested" / "dir" / "history.txt")
    queue = MessageQueue(filename)
    queue.publish("<mozz> hello")

    with open(filename) as fp:
        assert fp.read().endswith("<mozz> hello\n")


def test_subscribe_receives_published_message(tmp_path):
    queue = MessageQueue(str(tmp_path / "history.txt"))
    deferred = queue.subscribe()

    results = []
    deferred.addCallback(results.append)

    queue.publish("<mozz> hi")
    assert len(results) == 1
    assert results[0].endswith("<mozz> hi\n")

    # Listeners are one-shot; they drop off after the first message
    queue.publish("<mozz> hi again")
    assert len(results) == 1
