The base class for all style collections.

**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public abstract class StyleCollectionBase : TreeOidWrapper,
	IEnumerable<ObjectId>
```

#### Visual Basic

```
Public MustInherit Class StyleCollectionBase _
	Inherits TreeOidWrapper _
	Implements IEnumerable(Of ObjectId)
```

#### Visual C++

```
public ref class StyleCollectionBase abstract : public TreeOidWrapper,
	IEnumerable<ObjectId>
```

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.DatabaseServices.Styles.StyleCollectionBase\
          [Autodesk.Civil.DatabaseServices.Styles.AlignmentDesignCheckSetCollection](AlignmentDesignCheckSetCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.AlignmentLabelSetStyleCollection](AlignmentLabelSetStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.AlignmentStyleCollection](AlignmentStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.AssemblyStyleCollection](AssemblyStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.BandStyleCollection](BandStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.BuildingSiteStyleCollection](BuildingSiteStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.CantViewStyleCollection](CantViewStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.CatchmentStyleCollection](CatchmentStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.CodeSetStyleCollection](CodeSetStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.CorridorStyleCollection](CorridorStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.FeatureLineStyleCollection](FeatureLineStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.GradingCriteriaSetCollection](GradingCriteriaSetCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.GradingStyleCollection](GradingStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.GroupPlotStyleCollection](GroupPlotStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.InterferenceStyleCollection](InterferenceStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.IntersectionStyleCollection](IntersectionStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.LabelStyleCollection](LabelStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.LinkStyleCollection](LinkStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.MarkerStyleCollection](MarkerStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.MassHaulLineStyleCollection](MassHaulLineStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.MassHaulViewStyleCollection](MassHaulViewStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.MatchLineStyleCollection](MatchLineStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.ParcelStyleCollection](ParcelStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.PartsListCollection](PartsListCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.PipeRuleSetStyleCollection](PipeRuleSetStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.PipeStyleCollection](PipeStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.PointCloudStyleCollection](PointCloudStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.PointStyleCollection](PointStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.PressureAppurtenanceStyleCollection](PressureAppurtenanceStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.PressureFittingStyleCollection](PressureFittingStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.PressurePartListCollection](PressurePartListCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.PressurePipeStyleCollection](PressurePipeStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.ProfileDesignCheckSetCollection](ProfileDesignCheckSetCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.ProfileLabelSetStyleCollection](ProfileLabelSetStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.ProfileStyleCollection](ProfileStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.ProfileViewBandSetStyleCollection](ProfileViewBandSetStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.ProfileViewStyleCollection](ProfileViewStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.ProjectionStyleCollection](ProjectionStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.QuantityTakeoffCriteriaCollection](QuantityTakeoffCriteriaCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SampleLineStyleCollection](SampleLineStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SectionLabelSetStyleCollection](SectionLabelSetStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SectionStyleCollection](SectionStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SectionViewBandSetStyleCollection](SectionViewBandSetStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SectionViewStyleCollection](SectionViewStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.ShapeStyleCollection](ShapeStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SheetStyleCollection](SheetStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SlopePatternStyleCollection](SlopePatternStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.StructureRuleSetStyleCollection](StructureRuleSetStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.StructureStyleCollection](StructureStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SuperelevationViewStyleCollection](SuperelevationViewStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SurfaceStyleCollection](SurfaceStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SurveyFigureStyleCollection](SurveyFigureStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.SurveyNetworkStyleCollection](SurveyNetworkStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.TableStyleCollection](TableStyleCollection.md)\
          [Autodesk.Civil.DatabaseServices.Styles.ViewFrameStyleCollection](ViewFrameStyleCollection.md)\

## See Also

[StyleCollectionBase Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/1ca4ed5a-6953-650d-7ed0-1c7a7444c22e.htm)

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
