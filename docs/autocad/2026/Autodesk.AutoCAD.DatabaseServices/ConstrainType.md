### Description

This .NET class wraps the `AcDbHelix::ConstrainType` ObjectARX enum. A constraint is used to make a variable constant. When using the height constraint, changes to any other parameters will not change the height.

When you use a constraint, the order in which you set the properties on the helix is important. For example, to constrain the number of turns, you must set the number of turns before setting the height or turn height.

### C#

```
public enum ConstrainType {
  TurnHeight,
  Turns,
  Height
}
```

### Visual Basic

```
Public Enum ConstrainType
  TurnHeight
  Turns
  Height
End Enum
```

### Members

| Members | Description |
| --- | --- |
| TurnHeight |  |
| Turns |  |
| Height |  |
