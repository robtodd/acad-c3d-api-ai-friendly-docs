A class that exposes constants that can be used to add special characters to query strings.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class PointGroupQueryToken
```

#### Visual Basic

```
Public Class PointGroupQueryToken
```

#### Visual C++

```
public ref class PointGroupQueryToken
```

## Remarks

You should use the ValueDelimiter and SingleQuoteCode constants exposed by this class to
create query strings. Using ValueDelimiter protects your code from possible future changes
in the token used for this purpose.
SingleQuoteCode can be used when you need to add a single quote to a query string, where the
' character also demarks the end of a sub-string.

## Inheritance Hierarchy

System.Object\
  Autodesk.Civil.DatabaseServices.PointGroupQueryToken\

## See Also

[PointGroupQueryToken Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/9ae6e8a6-cca6-ee09-827d-7a13a82d56ba.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
