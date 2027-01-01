# API 개발 기본

## 회원 등록 api

- 템플릿 뷰를 반환하는 컨트롤러와 api 방식의 컨트롤러의 패키지를 분리한다.
  - 둘은 예외 처리를 하는 방식이 다르다.
  - ex. api 방식은 json 형식으로 응답을 보낸다.

### saveMemberV1

MemberApiController
```java
// @RestController = @Controller + @ResponseBody
// @ResponseBody는 데이터를 json이나 xml로 보낼 때 사용한다.
@RestController
@RequiredArgsConstructor
public class MemberApiController {

    private final MemberService memberService;

    @PostMapping("/api/v1/members")
    // @RequestBody가 json 데이터를 객체로 바꿔준다.
    public CreateMemberResponse saveMemberV1(@RequestBody @Valid Member member) {
        Long id = memberService.join(member);

        return new CreateMemberResponse(id);
    }

    @Data
    static class CreateMemberResponse {
        private Long id;

        public CreateMemberResponse(Long id) {
            this.id = id;
        }
    }
}
```

Member
```java
@Entity
@Getter
@Setter
public class Member {

  ...

    // validation을 위한 애너테이션
    @NotEmpty
    private String name;

}
```

- @RestController
  - @Controller + @ResponseBody
  - @ResponseBody는 데이터를 json이나 xml로 보낼 때 사용한다.
- @RequestBody
  - json으로 온 바디를 Member 객체로 변환한다.
- @Valid
  - validation을 체크해준다.

### 문제점

- 프레젠테이션 레이어(컨트롤러)의 validation을 위한 로직이 엔티티에 들어가있다.
  - 어떤 API에서는 validation이 필요하지 않을 수 있다.
  - 엔티티의 필드명을 바꾸면 API 스펙 자체가 바뀌어버린다.
  - 수 많은 엔티티 필드 중에 무슨 값이 들어올지 모른다.
  - 실무에서는 한 엔티티에 대해 API가 다양하게 만들어진다.
    - 하나의 엔티티에 각각의 API를 위한 모든 요구사항을 담기 어렵다.

### saveMemberV2
```java
@RestController
@RequiredArgsConstructor
public class MemberApiController {

    private final MemberService memberService;

    @PostMapping("/api/v2/members")
    public CreateMemberResponse saveMemberV2(@RequestBody @Valid CreateMemberRequest request) {
        Member member = new Member();
        member.setName(request.getName());
        Long id = memberService.join(member);

        return new CreateMemberResponse(id);
    }

    @Data
    static class CreateMemberRequest {
        private String name;
    }

    @Data
    static class CreateMemberResponse {

        private Long id;

        public CreateMemberResponse(Long id) {
            this.id = id;
        }
    }
}
```
- API 요청 스펙에 맞춰 별도의 DTO를 파라미터로 받는다.
  - Entity와 프레젠테이션 계층 로직을 분리할 수 있다.
  - Entity와 API 스펙을 명확하게 분리한다.
  - Entity가 변해도 API 스펙이 변하지 않는다.
  - 실무에서는 API 스펙에 Entity를 노출하면 안된다.

## 회원 수정 API
```java
@RestController
@RequiredArgsConstructor
public class MemberApiController {

    @PutMapping("/api/v2/members/{id}")
    public UpdateMemberResponse updateMemberV2(@PathVariable("id") Long id,
                                               @RequestBody @Valid UpdateMemberRequest request) {

        memberService.update(id, request.getName());
        // 트랜잭션이 끝난 후 다시 커리해서 가져온다.
        Member member = memberService.findOne(id);

        return new UpdateMemberResponse(member.getId(), member.getName());
    }

    @Data
    static class UpdateMemberRequest {
        private String name;
    }

    @Data
    @AllArgsConstructor
    static class UpdateMemberResponse {
        private Long id;
        private String name;
    }
}
```
- update할 때 사용했던 member 대신 새로 쿼리해서 member 값을 가져온다.
  - 혹은 update 했던 값의 id 정도는 가져와서 다시 쿼리한다.
  - 기존 member를 그대로 사용하면 update에서 커맨드와 쿼리가 같이 있는 모양이 되기 때문이다.
  - 커맨드와 쿼리를 분리하는 연습을 하면 유지보수가 쉬워진다.
- 커맨드
  - update를 하기 위한 변경성 메서드

```java
@Service
@Transactional(readOnly = true)
@RequiredArgsConstructor
public class MemberService {

    @Transactional
    public void update(Long id, String name) {
        Member member = memberRepository.findOne(id);
        // 변경 감지를 사용한다.
        member.setName(name);
    }
}
```
- 변경 감지에 의해 영속 상태의 member는 @Transactional이 끝나는 시점에 flush() 하고 DB 트랜잭션을 커밋한다.

### 오류 정정
- 회원 정보를 부분 업데이트 하지만 PUT을 사용하고 있다.
  - PUT
    - 전체 업데이트
  - PATCH, POST
    - 부분 업데이트

## 회원 조회 API
```java
@RestController
@RequiredArgsConstructor
public class MemberApiController {

    private final MemberService memberService;

    @GetMapping("/api/v1/members")
    public List<Member> membersV1() {
        return memberService.findMembers();
    }
}
```
- Entity를 그대로 반환하면 Entity 내용이 외부에 다 노출된다.
- 화면에 뿌리기 위한 프레젠테이션 로직이 Entity에 추가되면 안된다.
- 특정 필드에 @JsonIgnore를 넣을 수도 있지만 다양한 api가 Entity를 사용하기 때문에 사용하면 안된다.
- Entity가 변경되면 API 스펙이 바뀌어버린다.

### 엔티티 외부 노출
- Entity 대신에 API 스펙에 맞는 별도의 DTO를 노출해야 한다.
  - 어떤 API는 name 필드가 필요하지만, 어떤 API는 name 필드가 필요 없을 수 있다.
```java
@RestController
@RequiredArgsConstructor
public class MemberApiController {

    private final MemberService memberService;

    @GetMapping("/api/v2/members")
    public Result memberV2() {
        List<Member> members = memberService.findMembers();

        List<MemberDto> collect = members.stream()
                .map(member -> new MemberDto(member.getName()))
                .collect(Collectors.toList());

        return new Result(collect);
    }

    @Data
    @AllArgsConstructor
    static class Result<T> {
        private T data;
    }

    @Data
    @AllArgsConstructor
    static class MemberDto {
        private String name;
    }
}
```
- 내가 노출할 데이터만 별도의 DTO로 만든다.
  - Result로 한 번 감싸줘서 향후 필요한 필드를 추가할 수 있게 한다.
  - 감싸주지 않으면 바로 json 배열 타입으로 나가면서 수정에 대한 유연성이 떨어진다.

```java
@Data
@AllArgsConstructor
static class Result<T> {
    private T data;
    private Integer count;
}
```
- 수정 사항 발생 시 위와 같이 수정한다.
