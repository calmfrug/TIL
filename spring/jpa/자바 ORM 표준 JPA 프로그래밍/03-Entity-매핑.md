# Entity 매핑

## 객체와 테이블 매핑

### @Entity

JPA가 관리하는 객체이다. JPA를 사용하여 테이블과 매핑할 클래스는 이 어노테이션을 반드시 사용해야 한다.
- 기본 생성자를 필수로 구현해야 한다.
    - 파라미터가 없는 public or protected 생성자
- final, enum, interface, inner 클래스에 사용 불가하다.
- DB에 저장할 필드에는 final 사용이 불가하다.

#### name 속성
- jpa에 사용할 엔티티 이름을 지정한다.
- 기본값은 클래스명이다.
- 같은 이름이 존재하는것이 아니면 가급적 기본값을 사용하자.

### @Table
Entity와 매핑할 테이블을 지정한다.

#### name 속성
- 매핑할 테이블 이름을 지정한다.
- 실제 쿼리 역시 name에 지정한 테이블로 날아간다.
- 엔티티 이름을 기본값으로 사용한다.

#### catalog 속성
- db catalog를 매핑한다.

#### schema 속성
- 데이터베이스 schema 매핑.

- uniqueConstraints(DDL) 속성
DDL 생성 시에 유니크 제약 조건 생성.

## 데이터베이스 스키마 자동 생성
- JPA는 애플리케이션 실행 시점에 DDL을 자동 생성하게 할 수 있다.
- 데이터베이스 방언을 활용해 DB에 맞는 DDL을 생성한다.
- 미리 테이블을 만들지 않아도 되므로 객체 중심의 개발을 할 수 있는 장점이 있다.
- 운영에선 쓰면 안되고 개발 단계에서 쓰면 좋다.
- 각 SQL 방언에 맞춰 생성해준다.

![](/assets/스키마.png)

### 주의사항
- 운영 서버에서는 절대 create, create-drop, update를 사용하지말자.
- 로컬 서버를 제외한 서버는 직접 스크립트를 짜서 반영하도록 하자.

## DDL 생성 기능

### 제약 조건 추가

`@Column(nullable = false, length = 10)`

### 유니크 제약 조건 추가

`@Table(uniqueConstraints = {@UniqueConstraint( name = "NAME_AGE_UNIQUE", columnNames = {"NAME", "AGE"} )})`

- 위 조건들은 DB에만 영향을 미친다.
- DDL 생성에만 관여.

## 필드와 컬럼 매핑

```java
@Entity
public class Member {

    @Id
    private Long id;

    // DB의 칼럼 명을 따로 명시할 수 있다.
    @Column(name = "name")
    private String username;

    private Integer age;

    // DB에는 enum 타입이 없어서 이 애너테이션을 달아줘야 한다.
    @Enumerated(EnumType.STRING)
    private RoleType roleType;

    // 날짜 타입은 @Temporal을 달아준다.
    // DB는 DATE, TIME, TIMESTAMP로 나뉘기 때문에 정보를 줘야 한다.
    @Temporal(TemporalType.TIMESTAMP)
    private Date createdDate;

    @Temporal(TemporalType.TIMESTAMP)
    private Date lastModifiedDate;

    // varchar를 넘어서는 큰 컨텐츠를 넣고 싶을 때 사용한다.
    // String 타입이면 DB에서 clob으로 생성된다.
    @Lob
    private String description;

    // getter, setter
}
```

![](/assets/필드.png)


### @Column

![](/assets/컬럼.png)

### @Enumerated

![](/assets/인엄.png)

- 자바 enum 타입 매핑시 사용.
- `ORDINAL`은 사용하지 말자.

### @Temporal

![](/assets/템퍼럴.png)
- 날짜 타입을 매핑할 때 사용한다.
- 최신 하이버네이트 사용시 생략가능하게 지원해준다.

### @Lob

- db blob타입과 clob타입을 매핑한다.
- 지정할 수 잇는 속성은 없으며 문자면 clob 나머지는 blob로 매핑한다.

### @Transient
- 필드 매핑을 사용하지 않을 때 사용한다.
- db에 저장이나 조회가 되지 않는다.
- 주로 메모리 상에서 임시로 어떤 값을 저장할 때 사용한다.

## 기본 키 매핑

### 직접 할당
- `@Id`만 사용하는 방식이다.

### 자동 생성
- `@GeneratedValue`를 추가한 방식이다.

#### IDENTITY

- 기본 키 생성을 DB에 위임한다.
- DB에 insert SQL을 실행하여야 ID 값을 알 수 있다.
- JPA는 identity 전략에서만 `em.persist()`로 호출하자 마자 바로 insert 쿼리를 날린다.
    - 영속성 컨텍스트에서 관리되려면 PK값이 필요하기 때문.

#### SEQUENCE
- DB에 시퀀스 오브젝트를 생성하여 이 값을 통해 세팅한다.
- JPA는 전략이 sequence면 id값을 DB에서 먼저 가져온다.
    - 이와 동시에 다음 시퀀스 값으로 이동.
    - 이 때문에 `persist()`시점에 id를 조회 가능하다.
- 이 상태로 영속성 컨텍스트에 남아있다가 실제 커밋 시점에 insert 쿼리를 날린다.

하지만 이렇게 매번 db와 통신하는것이 서버에 부담을 줄 수 있기 때문에 `allocationSize`를 사용할 수 있다.
- 기본값 50개를 DB에서 가져와 메모리 상에 일단 준비해놓고 거기서 사용한다.
    - 여러 데이터를 이어서 persist() 하면서 next value를 call 하지 않는다.
- 다 쓰면 다시 call 해서 그 다음 50개를 가져온다.
- 여러 웹 서버가 있어도 동시성 문제 없이 다양한 이슈가 해결된다.

#### Table
- 키 생성 전용 테이블을 만들어 db 시퀀스를 흉내내는 전략이다.
- 모든 데이터베이스에 적용 가능하나 테이블이 따로 생기다보니 성능에 안좋은 영향.

### 권장하는 식별자 전략
- 기본키 제약 조건
    - Not null
    - 유일성
    - 불변성
- 변하면 안되는 조건이 미래까지 지켜질만한 자연키를 찾기가 어렵다.
- 예제에서 살펴봤듯이 대리키(대체키)를 사용하는것이 좋다.
    - Long 타입
    - 시퀀스, UUID 등의 대체키
    - 키 생성 전략 조합(회사 관례 등)

## 실전 예제-1

### 테이블 설계

![](/assets/테이블설계.png)

### 엔티티 설계와 매핑

![](/assets/엔티티설계.png)

테이블과 엔티티를 똑같이 설계하여 코드를 작성하였다.

이렇게 됐을때의 문제점은 다음과 같다.

- 주문한 회원을 찾기위해
    - `order`를 조회하고
    - `memberId`를 찾아
    - 다시 `member`를 조회해야 한다.
- 객체는 참조를 통해 쭉쭉쭉 찾아가야 하지만 이러한 설계는 식별자를 통해 찾아가므로 흐름이 끊겨버린다. 이러한 설계는 객체지향스럽지 않다.

### 데이터 중심 설계의 문제점
- 테이블의 외래키를 그대로 찾아온다.
- 객체 그래프 탐색이 불가능하다.
- 참조가 없으므로 앞서만든 UML도 오류라고 볼 수 있다.
    - 엔티티 매핑 다이어그램을 보면 id만 존재할 뿐 실제로 참조는 다 끊기는 모습이다.

이러한 문제점을 연관관계 매핑을 통해 해결이 가능하다.
