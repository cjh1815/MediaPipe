MediaPipe 컴퓨터 비전 예제: 얼굴 및 손 인식

이 프로젝트는 Google의 MediaPipe 프레임워크를 사용하여 실시간 비디오 스트림에서 **얼굴(Face Detection)**과 **손(Hand Landmarks)**을 감지하고 추적하는 두 가지 Python 예제 스크립트를 제공합니다.

1. 프로젝트 개요

파일명

기능

MediaPipe 모듈

face_detector.py

실시간 영상에서 얼굴을 감지하고 경계 상자 및 주요 특징점(Keypoints)을 표시합니다.

face_detection

hand_detector.py

실시간 영상에서 손을 감지하고 21개의 손 랜드마크(Landmarks)와 연결선(Connections)을 표시합니다.

hands

2. 요구 사항 및 설치

이 프로젝트를 실행하려면 Python 3 환경과 아래 라이브러리가 필요합니다.

요구 라이브러리

opencv-python

mediapipe

설치 방법

터미널에서 다음 명령어를 사용하여 필요한 라이브러리를 설치합니다.

pip install opencv-python mediapipe


3. 실행 방법

각 스크립트는 기본적으로 **웹캠(카메라 인덱스 0)**을 입력 소스로 사용하도록 설정되어 있습니다.

3.1. 얼굴 인식 (face_detector.py) 실행

python face_detector.py


주요 특징:

model_selection=1 (전체 범위 모델)을 사용하여 먼 거리의 얼굴도 감지하려고 시도합니다.

감지된 얼굴 주변에 경계 상자와 6개의 얼굴 특징점(눈, 귀, 코 등)이 그려집니다.

3.2. 손 인식 (hand_detector.py) 실행

python hand_detector.py


주요 특징:

최대 2개의 손을 감지하도록 설정되어 있습니다.

감지된 손에 21개의 랜드마크와 뼈대 연결선이 그려집니다.

4. 코드 상세 설명

A. face_detector.py (얼굴 인식)

# FaceDetection 객체 초기화: 먼 거리까지 탐지하는 전체 범위 모델(1) 사용
face_detection = mp_face_detection.FaceDetection(
    model_selection=1, 
    min_detection_confidence=0.5 
)

# ... (중략) ...

# 얼굴 검출 결과 표시
if result.detections:
    for detection in result.detections:
        # draw_detection 함수를 사용하여 경계 상자와 특징점 표시
        mp_drawing.draw_detection(image, detection)


B. hand_detector.py (손 인식 - 사용자가 제공한 초기 버전 기반)

주의: 아래 코드는 사용자가 처음에 제공한 원본 버전의 구조를 따릅니다.

# Hands 객체 초기화: 최대 2개의 손, 동영상 모드 설정
hands = mp_hands.Hands(
    static_image_mode=False,     
    max_num_hands=2,             
    min_detection_confidence=0.5, 
    min_tracking_confidence=0.5   
)

# ... (중략) ...

# 손 랜드마크 표시
if result.multi_hand_landmarks:
    for hand_landmarks in result.multi_hand_landmarks:
        # draw_landmarks 함수를 사용하여 21개 랜드마크와 연결선 표시
        mp_drawing.draw_landmarks(
            image,
            hand_landmarks,
            mp_hands.HAND_CONNECTIONS,
            mp_styles.get_default_hand_landmarks_style(),
            mp_styles.get_default_hand_connections_style()
        )


5. 종료 방법

두 스크립트 모두 실행 창이 활성화된 상태에서 키보드의 ESC 키를 누르면 정상적으로 종료됩니다.