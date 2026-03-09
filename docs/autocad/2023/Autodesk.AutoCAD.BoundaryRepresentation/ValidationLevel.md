### Description

The `ValidationLevel` enum sets the level of validation for a BREP object.

Setting the validation level on an object-by-object basis prevents any collisions between applications loaded simultaneously.

### Visual Basic

```
Public Enum ValidationLevel
  FullValidation
  NoValidation
End Enum
```

### C#

```
public enum ValidationLevel {
  FullValidation,
  NoValidation
}
```
