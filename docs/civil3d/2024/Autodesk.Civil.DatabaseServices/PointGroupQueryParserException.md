## Inheritance Hierarchy

SystemObject\
  SystemException\
    SystemSystemException\
      SystemArgumentException\
        Autodesk.Civil.DatabaseServicesPointGroupQueryParserException\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class PointGroupQueryParserException : ArgumentException
```

#### VB

```
Public Class PointGroupQueryParserException
	Inherits ArgumentException
```

#### C++

```
public ref class PointGroupQueryParserException : public ArgumentException
```

The PointGroupQueryParserException type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | Message | Gets the error message and the parameter name, or only the error message if no parameter name is set. (Inherited from ArgumentException) |
|  | ParamName | Gets the name of the parameter that causes this exception. (Inherited from ArgumentException) |
|  | [Position](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a0f2f28a-4ca3-f6e1-e354-27e04d0de61f.htm) | Returns the location index where the error was found inside of the query. |
|  | [Query](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d2d23811-e33a-e0bc-c0c2-ceb8e2d06b7a.htm) | Gets the query string that caused the error. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | GetObjectData | Sets the SerializationInfo object with the parameter name and additional exception information. (Inherited from ArgumentException) |

## Remarks

This exception is thrown when an error is detected when
the query string of a CustomPointGroupQuery is parsed.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
