package com.example.backend.adapter.driving.debug;

import com.example.backend.adapter.AdapterException;
import com.example.backend.adapter.driving.Result;
import com.example.backend.application.ApplicationException;
import com.example.backend.application.sys.lock.LockException;
import com.example.backend.domain.DomainException;
import com.example.backend.utility.UtilityException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.context.annotation.Conditional;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.util.ArrayList;
import java.util.Date;
import java.util.HashMap;
import java.util.Map;

/**
 * 调试响应 Controller
 */
@RestController
@Conditional(DebugCondition.class)
public class DebugResponseController {

    private static final Logger logger = LoggerFactory.getLogger(DebugResponseController.class);

    // =================================================================================================================

    @GetMapping("/debug/response/lock-exception")
    public void lockException() {
        throw new LockException("抛出 LockException");
    }

    @GetMapping("/debug/response/adapter-exception")
    public void adapterException() {
        throw new AdapterException("抛出 AdapterException");
    }

    @GetMapping("/debug/response/application-exception")
    public void applicationException() {
        throw new ApplicationException("抛出 ApplicationException");
    }

    @GetMapping("/debug/response/domain-exception")
    public void domainException() {
        throw new DomainException("抛出 DomainException");
    }

    @GetMapping("/debug/response/utility-exception")
    public void utilityException() {
        throw new UtilityException("抛出 UtilityException");
    }

    @GetMapping("/debug/response/runtime-exception")
    public void runtimeException() {
        throw new RuntimeException("抛出 RuntimeException");
    }

    // =================================================================================================================

    /**
     * 不操作 Response，返回 ResponseEntity，推荐
     */
    @GetMapping(value = "/debug/response/status-500", produces = "text/plain;charset=UTF-8")
    public ResponseEntity<String> status500() {
        return ResponseEntity
                .status(HttpStatus.INTERNAL_SERVER_ERROR)
                .body("HTTP CODE 500");
    }

    // /**
    //  * 只操作 Response，返回 String/ResponseEntity
    //  * 危险。Spring 可能会尝试再次写入 Body，导致 IllegalStateException: getOutputStream() has already been called 或内容重复
    //  * 避免使用
    //  */
    // @GetMapping(value = "/debug/response/status-500", produces = "text/plain;charset=UTF-8")
    // public String status500(HttpServletResponse response) {
    //     response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
    //     return "HTTP CODE 500";
    // }
    //
    // /**
    //  * 只操作 Response，不返回值 (void)，安全但不推荐，仅用于底层控制场景
    //  */
    // @GetMapping("/debug/response/status-500")
    // public void status500(HttpServletResponse response) throws IOException {
    //     response.setStatus(HttpStatus.INTERNAL_SERVER_ERROR.value());
    //     response.setContentType("text/plain;charset=UTF-8");
    //     response.getWriter().write("HTTP CODE 500");
    //     // 不要 return String
    // }
    //
    // /**
    //  * 可用但需注意
    //  */
    // @GetMapping(value = "/debug/response/status-500", produces = "text/plain;charset=UTF-8")
    // @ResponseStatus(HttpStatus.INTERNAL_SERVER_ERROR)
    // public String status500() {
    //     return "HTTP CODE 500";
    // }


    // =================================================================================================================

    /**
     * 调试响应，class 响应为 json
     */
    @GetMapping("/debug/response/class")
    public Result responseClass() {
        ResponseDebugClass c = new ResponseDebugClass();
        return Result.okData(c);
    }

    /**
     * 调试响应，嵌套 class 响应为 json
     */
    @GetMapping("/debug/response/nested-class")
    public Result responseNestedClass() {
        ResponseDebugNestedClass c = new ResponseDebugNestedClass();
        return Result.okData(c);
    }

    // =================================================================================================================

    /**
     * 调试用 class
     */
    public class ResponseDebugClass {

        private boolean isActive = false;

        public boolean getIsActive() {
            return this.isActive;
        }

        private Object objectNull = null;
        // private Object objectNew = new Object();  //无法转换

        private String stringNull = null;
        private String stringEmpty = "";
        private String stringEnglish = "English";
        private String stringChinese = "中文";

        private boolean booleanTrue = true;
        private boolean booleanFalse = false;

        private Boolean booleanClassNull = null;
        private Boolean booleanClassTrue = Boolean.TRUE;
        private Boolean booleanClassFalse = Boolean.FALSE;

        private int intZero = 0;
        private int intMin = Integer.MIN_VALUE;     //-2147483648
        private int intMax = Integer.MAX_VALUE;     // 2147483647

        private Integer intClassNull = null;
        private Integer intClassZero = 0;
        private Integer intClassMin = Integer.MIN_VALUE;    //-2147483648
        private Integer intClassMax = Integer.MAX_VALUE;    // 2147483647

        private long longZero = 0;
        private long longMin = Long.MIN_VALUE;      //-9223372036854775808
        private long longMax = Long.MAX_VALUE;      // 9223372036854775807

        private Long longClassNull = null;
        private Long longClassZero = 0L;
        private Long longClassMin = Long.MIN_VALUE;     //-9223372036854775808
        private Long longClassMax = Long.MAX_VALUE;     // 9223372036854775807

        private BigDecimal bigDecimalNull = null;
        private BigDecimal bigDecimalMin = BigDecimal.valueOf(Double.MIN_VALUE);    // 5e-324    "4.9E-324"
        private BigDecimal bigDecimalMax = BigDecimal.valueOf(Double.MAX_VALUE);    // 1.7976931348623157e+308   "1.7976931348623157E+308"

        private Date dateNull = null;
        private Date dateNow = new Date();
        private Date dateMin = new Date(0L);            // 0     "1970-01-01 08:00:00"
        private Date dateMax = new Date(Long.MAX_VALUE);    // 9.223372036854776e+18     "292278994-08-17 15:12:55"

        private LocalDateTime localDateTimeNull = null;
        private LocalDateTime localDateTimeNow = LocalDateTime.now();
        private LocalDateTime localDateTimeMin = LocalDateTime.MIN;     //"-999999999-01-01T00:00:00"
        private LocalDateTime localDateTimeMax = LocalDateTime.MAX;     //"+999999999-12-31T23:59:59.999999999"

        private LocalDate localDateNull = null;
        private LocalDate localDateNow = LocalDate.now();
        private LocalDate localDateMin = LocalDate.MIN;         //"-999999999-01-01"
        private LocalDate localDateMax = LocalDate.MAX;         //"+999999999-12-31"

        private LocalTime localTimeNull = null;
        private LocalTime localTimeNow = LocalTime.now();
        private LocalTime localTimeMin = LocalTime.MIN;     //"00:00:00"
        private LocalTime localTimeMax = LocalTime.MAX;     //"23:59:59.999999999"

        private ResponseDebugEnum enumNull = null;
        private ResponseDebugEnum enum1 = ResponseDebugEnum.ENUM_1;
        private ResponseDebugEnum enum2 = ResponseDebugEnum.ENUM_2;

        public Object getObjectNull() { return objectNull; }

        // public Object getObjectNew() { return objectNew; }

        public String getStringNull() { return stringNull; }

        public String getStringEmpty() { return stringEmpty; }

        public String getStringEnglish() { return stringEnglish; }

        public String getStringChinese() { return stringChinese; }

        public boolean isBooleanTrue() { return booleanTrue; }

        public boolean isBooleanFalse() { return booleanFalse; }

        public Boolean getBooleanClassNull() { return booleanClassNull; }

        public Boolean getBooleanClassTrue() { return booleanClassTrue; }

        public Boolean getBooleanClassFalse() { return booleanClassFalse; }

        public int getIntZero() { return intZero; }

        public int getIntMin() { return intMin; }

        public int getIntMax() { return intMax; }

        public Integer getIntClassNull() { return intClassNull; }

        public Integer getIntClassZero() { return intClassZero; }

        public Integer getIntClassMin() { return intClassMin; }

        public Integer getIntClassMax() { return intClassMax; }

        public long getLongZero() { return longZero; }

        public long getLongMin() { return longMin; }

        public long getLongMax() { return longMax; }

        public Long getLongClassNull() { return longClassNull; }

        public Long getLongClassZero() { return longClassZero; }

        public Long getLongClassMin() { return longClassMin; }

        public Long getLongClassMax() { return longClassMax; }

        public BigDecimal getBigDecimalNull() { return bigDecimalNull; }

        public BigDecimal getBigDecimalMin() { return bigDecimalMin; }

        public BigDecimal getBigDecimalMax() { return bigDecimalMax; }

        public Date getDateNull() { return dateNull; }

        public Date getDateNow() { return dateNow; }

        public Date getDateMin() { return dateMin; }

        public Date getDateMax() { return dateMax; }

        public LocalDateTime getLocalDateTimeNull() { return localDateTimeNull; }

        public LocalDateTime getLocalDateTimeNow() { return localDateTimeNow; }

        public LocalDateTime getLocalDateTimeMin() { return localDateTimeMin; }

        public LocalDateTime getLocalDateTimeMax() { return localDateTimeMax; }

        public LocalDate getLocalDateNull() { return localDateNull; }

        public LocalDate getLocalDateNow() { return localDateNow; }

        public LocalDate getLocalDateMin() { return localDateMin; }

        public LocalDate getLocalDateMax() { return localDateMax; }

        public LocalTime getLocalTimeNull() { return localTimeNull; }

        public LocalTime getLocalTimeNow() { return localTimeNow; }

        public LocalTime getLocalTimeMin() { return localTimeMin; }

        public LocalTime getLocalTimeMax() { return localTimeMax; }

        public ResponseDebugEnum getEnumNull() { return enumNull; }

        public ResponseDebugEnum getEnum1() { return enum1; }

        public ResponseDebugEnum getEnum2() { return enum2; }
    }

    /**
     * 调试用嵌套 class
     */
    public class ResponseDebugNestedClass {

        private ResponseDebugClass cls = new ResponseDebugClass();
        private ArrayList<ResponseDebugClass> list = new ArrayList<>();
        private Map<String, Object> map = new HashMap<>();

        public ResponseDebugNestedClass() {
            list.add(new ResponseDebugClass());
            map.put("a", new ResponseDebugClass());
        }

        public ResponseDebugClass getCls() { return cls; }

        public ArrayList<ResponseDebugClass> getList() { return list; }

        public Map<String, Object> getMap() { return map; }
    }


    /**
     * 调试用枚举
     */
    public enum ResponseDebugEnum {

        ENUM_1(1, "枚举1"),
        ENUM_2(2, "枚举2"),
        ENUM_3(3, "枚举3");

        private int value;      // 值
        private String text;    // 文本

        public int getValue() { return value; }

        public String getText() { return text; }

        ResponseDebugEnum(int value, String text) {
            this.value = value;
            this.text = text;
        }

        /**
         * 根据值取枚举，找不到返回 null
         */
        public static ResponseDebugEnum getByValue(int value) {
            for (ResponseDebugEnum item : ResponseDebugEnum.values()) {
                if (item.value == value) {
                    return item;
                }
            }
            return null;
        }
    }
}


