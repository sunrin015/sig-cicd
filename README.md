# Sigmoid CICD Assets

`ninejuan/sig-cicd` 리포지토리 예시는 ECS CodeDeploy 배포에 필요한 템플릿(`templates/`)과 렌더링 스크립트(`scripts/render_codedeploy.py`)를 제공합니다. CodeBuild 백엔드 프로젝트는 이 리포지토리를 Source 스테이지에서 받아와 아래와 같이 사용합니다.

```bash
python scripts/render_codedeploy.py \
  --templates templates \
  --output /codebuild/output/src/codedeploy
```

환경 변수(`CONTAINER_NAME`, `TASK_FAMILY`, `TASK_ROLE_ARN`, `DYNAMODB_TABLE` 등)는 CodeBuild 환경에서 자동으로 공급되며, 스크립트가 템플릿을 채워 `codedeploy/taskdef.json`, `codedeploy/appspec.yaml`을 생성합니다.
