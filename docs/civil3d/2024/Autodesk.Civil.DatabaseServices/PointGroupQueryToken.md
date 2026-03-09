A class that exposes constants that can be used to add special characters to query strings.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesPointGroupQueryToken\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class PointGroupQueryToken
```

#### VB

```
Public Class PointGroupQueryToken
```

#### C++

```
public ref class PointGroupQueryToken
```

The PointGroupQueryToken type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [PointGroupQueryToken](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9165201b-60fd-9150-3330-86fcd8d01dd0.htm) | Initializes a new instance of the PointGroupQueryToken class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AND](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d20a3239-8924-d33b-630d-4598395e9a9e.htm) | Gets the query string token for a logical AND. |
|  | [ClosingParenthesis](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/efd74bfd-339d-e532-c2c1-81f39fa5f5ca.htm) | Gets the query string token for a closing parenthesis. |
|  | [Equal](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4c6f7dbd-2e14-5105-1864-9d0333510031.htm) | Gets the query string token for a logical equals comparison. |
|  | [FullDescriptionField](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/06b039e5-6ecf-a3ae-fe94-02707dd237fb.htm) | Gets the full description. |
|  | [GreaterThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8f3fa864-8c56-dba6-6e3c-3d3d70613f86.htm) | Gets the query string token for a greater than comparison. |
|  | [GreaterThanOrEqual](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ce8fac37-c3e5-dbe4-5ff2-a18cad084fef.htm) | Gets the query string token for a greater-than-or-equal comparison. |
|  | [LessThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e9635548-9498-ddaa-c8b8-65e34860d6e9.htm) | Gets the query string token for a less than comparison. |
|  | [LessThanOrEqual](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e1190e8f-9698-aa8b-e807-1dcc2e15449e.htm) | Gets the query string token for a less-than-or-equal comparison. |
|  | [NameField](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/abca1b1a-34e1-c199-2d40-c2d279dd0726.htm) | Gets the name for the PointGroupQueryToken. |
|  | [NOT](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/750d1998-6bb1-d558-f575-7bfd6d7f48b3.htm) | Gets the query string token for a logical NOT. |
|  | [NotEqual](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/090bef99-541b-fb0f-0c83-efef61aa4d19.htm) | Gets the query string token for a logical not equals comparison. |
|  | [OpeningParenthesis](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/068dab6f-9eda-242b-c935-34f88180beeb.htm) | Gets the query string token for an opening parenthesis. |
|  | [OR](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/964033b7-97eb-ee7c-be93-81763858cb49.htm) | Gets the query string token for a logical OR. |
|  | [PointElevationField](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fb115af8-78b5-5827-4030-8808ccb44c5c.htm) | Gets the query string token for a point elevation field. |
|  | [PointGroupField](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/826b298d-c9d5-70b5-a028-3ee0c9aecf18.htm) | Gets the query string token for a point group field. |
|  | [PointNumberField](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7f303faf-8563-04c2-e7e0-e12d524cf2b3.htm) | Gets the query string token for a point number field. |
|  | [RawDescriptionField](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c8ec6a21-ff5e-e078-93fe-d8db76b60bbf.htm) | Gets the raw description. |
|  | [SingleQuoteCode](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/04a14c1a-915b-213f-12d8-4dc32377520f.htm) | Gets the query string token for a single quote. |
|  | [ValueDelimiter](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4600fbf2-6368-71ee-d5f7-1f3d9bf3dbc6.htm) | Gets the query string token for a value delimiter. |

## Remarks

You should use the ValueDelimiter and SingleQuoteCode constants exposed by this class to
create query strings. Using ValueDelimiter protects your code from possible future changes
in the token used for this purpose.
SingleQuoteCode can be used when you need to add a single quote to a query string, where the
' character also demarks the end of a sub-string.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
