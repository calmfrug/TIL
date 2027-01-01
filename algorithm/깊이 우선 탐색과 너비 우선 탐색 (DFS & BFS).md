# 깊이 우선 탐색과 너비 우선 탐색 (DFS & BFS)

## 탐색

많은 양의 데이터 중에서 원하는 데이터를 찾는 과정을 의미한다. 프로그래밍에서는 그래프, 트리 등의 자료구조 안에서 탐색을 하는 문제를 자주 다룬다. 대표적인 탐색 알고리즘으로 DFS와 BFS가 있다. 두 알고리즘을 이해하기 위해서는 자료구조인 스택과 큐에 대한 이해가 전제되어야 한다.

![](https://blog.kakaocdn.net/dn/cyaNIZ/btsk28iYxaH/QeN8Na7i9kB1KwMcaImhp0/img.png)

- 깊이 우선 탐색(DFS, Depth First Search):
  - 동작 원리: 스택
  - 구현 방법: 재귀 함수 사용
  - 탐색 순서: 1 → 2 → 7 → 6 → 8 → 3 → 4 → 5 (1부터 시작하고 작은 순서부터 탐색한다고 가정)
  - 수행 과정
    1. 탐색 시작 노드를 스택에 삽입하고 방문 처리를 한다.
    2. 스택의 최상단 노드에 방문하지 않은 인접한 노드가 하나라도 있으면 그 노드를 스택에 넣고 방문 처리하고 방문하지 않은 인접 노드가 없으면 스택에서 최상단 노드를 꺼낸다.
    3. 2번의 과정을 더 이상 수행할 수 없을 때까지 반복한다.
- 너비 우선 탐색 (BFS, Breadth First Search): 가까운 노드부터 탐색하는 알고리즘
  - 동작 원리: 큐
  - 구현 방법: 큐 자료 구조 사용
  - 탐색 순서: 1 → 2 → 3 → 8 → 7 → 4 → 5 → 6 (1부터 시작하고 작은 순서부터 탐색한다고 가정)
  - 수행 과정
    1. 탐색 시작 노드를 큐에 삽입하고 방문 처리를 한다.
    2. 큐에서 노드를 꺼낸 뒤에 해당 노드의 인접 노드 중에서 방문하지 않은 노드를 모두 큐에 삽입하고 방문 처리한다
    3. 2번의 과정을 더 이상 수행할 수 없을 때까지 반복한다

## 자료 구조

데이터를 표현하고 관리하고 처리하기 위한 구조를 의미하고 그 중 스택과 큐는 자료구조의 기초 개념으로 삽입과 삭제 두 가지 핵심적인 함수로 구성된다. 스택은 선입후출 구조를 큐는 선입선출 구조를 가지고 있다.

# 깊이 우선 탐색(DFS)

자바로 작성한 깊이 우선 탐색의 소스 코드는 아래와 같다.

```java
import java.util.*;

public class Main
{
    public final static int GRAPH_LIST_SIZE = 9;
    public static boolean[] visitedFlag = new boolean[GRAPH_LIST_SIZE];
    public static ArrayList<ArrayList<Integer>> graph = new ArrayList<ArrayList<Integer>>();

    public static void main(String[] args) {
        // 리스트 초기화
        for (int i = 0; i < GRAPH_LIST_SIZE; i++) {
            graph.add(new ArrayList<Integer>());
        }

        // 노드 1에 연결된 노드 정보 저장
        graph.get(1).add(2);
        graph.get(1).add(3);
        graph.get(1).add(8);

        // 노드 2에 연결된 노드 정보 저장
        graph.get(2).add(1);
        graph.get(2).add(7);

        // 노드 3에 연결된 노드 정보 저장
        graph.get(3).add(1);
        graph.get(3).add(4);
        graph.get(3).add(5);

        // 노드 4에 연결된 노드 정보 저장
        graph.get(4).add(3);
        graph.get(4).add(5);

        // 노드 5에 연결된 노드 정보 저장
        graph.get(5).add(3);
        graph.get(5).add(4);

        // 노드 6에 연결된 노드 정보 저장
        graph.get(6).add(7);

        // 노드 7에 연결된 노드 정보 저장
        graph.get(7).add(2);
        graph.get(7).add(6);
        graph.get(7).add(8);

        // 노드 8에 연결된 노드 정보 저장
        graph.get(8).add(1);
        graph.get(8).add(7);

        dfs(1);
    }

    // DFS 탐색을 위한 재귀함수
    public static void dfs(int point){
        // 현재 노드 방문 처리
        visitedFlag[point] = true;
        System.out.print(point + " ");

        // 인접 노드 방문
        for(int node : graph.get(point)){
            if(!visitedFlag[node]){
                 dfs(node);
            }
        }
    }
}
```

# 너비 우선 탐색(BFS)

자바로 작성한 너비 우선 탐색의 소스 코드는 아래와 같다.

```java
import java.util.*;

public class Main
{
    public final static int GRAPH_LIST_SIZE = 9;
    public static boolean[] visitedFlag = new boolean[GRAPH_LIST_SIZE];
    public static ArrayList<ArrayList<Integer>> graph = new ArrayList<ArrayList<Integer>>();

	public static void main(String[] args) {
		// 리스트 초기화
        for (int i = 0; i < GRAPH_LIST_SIZE; i++) {
            graph.add(new ArrayList<Integer>());
        }

        // 노드 1에 연결된 노드 정보 저장
        graph.get(1).add(2);
        graph.get(1).add(3);
        graph.get(1).add(8);

        // 노드 2에 연결된 노드 정보 저장
        graph.get(2).add(1);
        graph.get(2).add(7);

        // 노드 3에 연결된 노드 정보 저장
        graph.get(3).add(1);
        graph.get(3).add(4);
        graph.get(3).add(5);

        // 노드 4에 연결된 노드 정보 저장
        graph.get(4).add(3);
        graph.get(4).add(5);

        // 노드 5에 연결된 노드 정보 저장
        graph.get(5).add(3);
        graph.get(5).add(4);

        // 노드 6에 연결된 노드 정보 저장
        graph.get(6).add(7);

        // 노드 7에 연결된 노드 정보 저장
        graph.get(7).add(2);
        graph.get(7).add(6);
        graph.get(7).add(8);

        // 노드 8에 연결된 노드 정보 저장
        graph.get(8).add(1);
        graph.get(8).add(7);

        bfs(1);
	}

	// BFS 탐색을 위한 재귀함수
	public static void bfs(int point){
	    Queue<Integer> queue = new LinkedList<Integer>();

	    // 현재 노드 방문 처리
	    queue.offer(point);
	    visitedFlag[point] = true;

	    while(!queue.isEmpty()){
	        int target = queue.poll();
	        System.out.print(target + " ");

	        // 인접 노드 방문
	        for(int node : graph.get(target)){
	            if(!visitedFlag[node]){
	                queue.offer(node);
	                visitedFlag[node] = true;
	            }
	        }
	    }

	}
}
```

# DFS, BFS를 활용하면 좋은 경우

DFS와 BFS를 활용하면 좋은 상황으로는 아래와 같은 상황들이 있다.

(1) 그래프의 모든 정점을 방문하는 것이 주요한 문제: DFS, BFS 모두 무방하다.

(2) 경로의 특징을 저장해둬야 하는 문제: 각 장점에 숫자가 있고 a 부터 b까지 가는 경로를 구하는데 경로에 같은 숫자가 있으면 안된다는 문제 등, 각각의 경로마다 특징을 저장해둬야 하는 경우는 DFS를 사용해야 한다. BFS는 경로의 특징을 저장하지 못한다.

(3) 최단거리를 구하는 문제: BFS가 유리하다. DFS의 경우 처음으로 발견되는 해답이 최단거리가 아닐 수 있지만 BFS의 경우 먼저 찾아지는 해답이 곧 최단거리이기 때문이다.

## 실전 활용

> 바킹독님의 실전 알고리즘 강의를 듣고 정리한 내용입니다.

###  BFS의 정의와 성질
*   **정의:** 다차원 배열(그래프)에서 각 칸을 방문할 때, **너비를 우선으로** 방문하는 알고리즘.
*   **비유:** 잔잔한 호수에 돌을 던졌을 때 물결이 퍼져나가는 모양과 같다. (시작점을 중심으로 거리 1인 곳, 그 다음 거리 2인 곳... 순서로 퍼져나감)
*   **용도:**
    1.  그래프 상에서 모든 점을 방문하고 싶을 때 (Flood Fill).
    2.  **최단 거리**를 구해야 할 때 (가중치가 1인 그래프에서).
*   **시간 복잡도:** $O(V + E)$ 혹은 행렬 기준 $O(R \times C)$. (칸의 개수만큼 시간 소요)

### 알고리즘 흐름 
1.  **시작하는 칸**을 큐에 넣고 방문했다는 표시를 남긴다.
2.  큐가 비어있지 않은 동안 다음을 반복한다:
    *   큐의 **가장 앞(front)** 원소를 꺼낸다 (`cur`).
    *   `cur`의 **상하좌우** 인접한 칸들을 확인한다.
    *   인접한 칸이 **범위를 벗어나지 않았고** & **아직 방문하지 않았다면**:
        *   큐에 넣는다 (`push`).
        *   방문했다는 표시를 남긴다.

### 구현 템플릿 (암기 필수)
자주 쓰이는 2차원 배열 BFS 기본 코드.
```cpp
#include <bits/stdc++.h>
using namespace std;
#define X first
#define Y second

int board[502][502]; // 맵 정보
bool vis[502][502]; // 방문 여부
int n, m; // 행, 열
int dx[4] = {1, 0, -1, 0};
int dy[4] = {0, 1, 0, -1};

int main(void){
    ios::sync_with_stdio(0); cin.tie(0);
    // ... 입력 처리 ...
    
    queue<pair<int,int>> Q;
    vis[0][0] = 1; // 시작점 방문 표시
    Q.push({0,0}); // 시작점 큐에 삽입
    
    while(!Q.empty()){
        pair<int,int> cur = Q.front(); Q.pop();
        for(int dir = 0; dir < 4; dir++){
            int nx = cur.X + dx[dir];
            int ny = cur.Y + dy[dir];
            
            // 1. 범위 체크 (가장 중요)
            if(nx < 0 || nx >= n || ny < 0 || ny >= m) continue;
            // 2. 방문 여부 및 갈 수 있는 칸인지 체크
            if(vis[nx][ny] || board[nx][ny] != 1) continue;
            
            vis[nx][ny] = 1; // ★ 큐에 넣을 때 방문 표시
            Q.push({nx, ny});
        }
    }
}
```

### BFS 응용 및 유형
#### 거리 측정 (Shortest Path)
*   단순 방문 여부(`vis`)만 체크하는 것이 아니라, **시작점으로부터의 거리**를 저장한다.
*   `dist` 배열을 -1로 초기화하고, 방문 시 `dist[nx][ny] = dist[cur.X][cur.Y] + 1` 로 갱신.

#### 시작점이 여러 개일 때 (Multi-Source BFS)
*   예: [BOJ 7576 토마토]. 익은 토마토가 여러 곳에 있는 경우.
*   **해결법:** 모든 시작점(익은 토마토)을 **큐에 미리 다 넣어두고** BFS를 시작하면 된다.

#### 시작점이 두 종류일 때 (불과 지훈이)
*   예: [BOJ 4179 불!]. 불도 번지고 지훈이도 이동해야 함.
*   **해결법:** 불에 대한 BFS를 먼저 돌려서 각 칸에 불이 도착하는 시간을 구하고, 그 다음 지훈이에 대한 BFS를 돌려서 불보다 빨리 도착할 수 있는지 비교한다.

###  자주 하는 실수 (주의사항)
1.  **방문 표시 시점:**
    *   큐에서 **뺄 때(pop)** 방문 표시를 하면 안 된다. 중복 방문이 발생하여 시간 복잡도가 폭발함.
    *   반드시 큐에 **넣을 때(push)** 방문 표시를 해야 한다.
2.  **범위 체크:**
    *   `nx`, `ny`가 배열 범위를 벗어나는지 확인하는 코드가 `vis` 배열 접근보다 **먼저** 와야 한다. (안 그러면 인덱스 에러 발생)
3.  **행(row)과 열(column) 혼동:**
    *   보통 `board[row][col]` 순서인데, `x`를 행으로, `y`를 열로 두는 경우(`board[x][y]`)와 좌표계(`(x, y)`)가 헷갈릴 수 있다.
    *   일관되게 `board[x][y]` (x가 행, y가 열)로 생각하는 것이 편하다.
