import pandas as pd
from mabe_kaggle.utils.eval import score

def test_submission_eval():
    solution = pd.DataFrame([
        {'video_id': 1, 'agent_id': 1, 'target_id': 2, 'action': 'attack', 'start_frame': 0, 'stop_frame': 10, 'lab_id': 1, 'behaviors_labeled': '["1,2,attack"]'},
        {'video_id': 1, 'agent_id': 1, 'target_id': 2, 'action': 'attack', 'start_frame': 30, 'stop_frame': 40, 'lab_id': 1, 'behaviors_labeled': '["1,2,attack"]'},
    ])
    submission = pd.DataFrame([
        {'video_id': 1, 'agent_id': 1, 'target_id': 2, 'action': 'attack', 'start_frame': 0, 'stop_frame': 40},
    ])
    res = score(solution, submission, row_id_column_name="")
    print(res)


if __name__ == "__main__":
    test_submission_eval()