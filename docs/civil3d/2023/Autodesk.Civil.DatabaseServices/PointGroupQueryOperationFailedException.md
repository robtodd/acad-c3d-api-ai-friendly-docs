This exception is thrown if the PointGroup object fails to set
or get the query object.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class PointGroupQueryOperationFailedException : ArgumentException
```

#### Visual Basic

```
Public Class PointGroupQueryOperationFailedException _
	Inherits ArgumentException
```

#### Visual C++

```
public ref class PointGroupQueryOperationFailedException : public ArgumentException
```

## Remarks

The query object is validated before
the PointGroup object is modified; therefore, a different
and more explicit exception is usually thrown. This exception is
raised when an error occurs in the low-level implementation, which
should seldom, if ever, occur.

## Inheritance Hierarchy

System.Object\
  System.Exception\
    System.SystemException\
      System.ArgumentException\
        Autodesk.Civil.DatabaseServices.PointGroupQueryOperationFailedException\

## See Also

[PointGroupQueryOperationFailedException Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/8e5cde8b-8568-1c51-3264-7469bb8621dd.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
