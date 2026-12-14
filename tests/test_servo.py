from unittest.mock import Mock
from servo import move_left, move_center, move_right

servo = Mock()

move_left(servo)
servo.min.assert_called_once()

move_center(servo)
servo.mid.assert_called_once()

move_right(servo)
servo.max.assert_called_once()

print("All servo function tests passed")